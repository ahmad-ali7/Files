#!/usr/bin/env python3
"""Align a recorded voice-over to SCRIPT_v6_READ.md and BUILD_SPEC.md scenes.

Usage (local Mac or cloud):
  pip install faster-whisper rapidfuzz
  python3 align_vo.py --audio makli_ep3_full.m4a --out vo_alignment/        # runs ASR (Whisper medium, Urdu) then aligns
  python3 align_vo.py --asr-json vo_alignment/asr.json --out vo_alignment/   # re-align without re-running ASR

Outputs (in --out): asr.json, SEGMENTS.csv (every script sentence -> start/end), SCENE_TIMING.csv (S01.. -> start/end),
TIMELINE.md (human-readable), pauses.csv (silences >= 0.45 s), ALIGN_REPORT.md (match quality + warnings).
Method: Whisper word timestamps -> dynamic-programming word alignment against the script text (fuzzy, diacritic-insensitive)
-> sentence times; scene anchors (BUILD_SPEC "Voice anchor") are fuzzy-searched in the script in order; scenes without a
reliable anchor fall back to the scaled spec time snapped to the nearest sentence start. Scene starts snap to the nearest
pause within 0.35 s so cuts land between phrases.
"""
import argparse, csv, json, os, re, subprocess, sys
from rapidfuzz import fuzz
HERE = os.path.dirname(os.path.abspath(__file__)); EP = os.path.dirname(HERE)

DIAC = re.compile('[ً-ٰٟۖ-ۭـ‌‍‎‏]')
def norm(t):
    t = DIAC.sub('', t)
    t = t.replace('ي','ی').replace('ك','ک').replace('ة','ہ').replace('ۃ','ہ').replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ۓ','ے').replace('ئ','ی').replace('ؤ','و')
    t = re.sub(r'[^\w\s]', ' ', t, flags=re.U)
    return re.sub(r'\s+', ' ', t).strip().lower()

# Latin names in BUILD_SPEC anchors -> Urdu as written in the script
LAT = {'Cousens':'کزنز','Kennedy':'کینیڈی','Wikipedia':'ویکیپیڈیا','Burton':'برٹن','Kinjhar':'کینجھر','Keenjhar':'کینجھر','Nuri':'نوری','Mai Makli':'مائی مکلی','Makli':'مکلی',
 'Thatta':'ٹھٹھہ','Samma':'سمہ','Arghun':'ارغون','Tarkhan':'ترخان','Armil':'ارمیل','Jam Nizamuddin':'جام نظام الدین','Jam Tamachi':'جام تماچی','Shaikh Hammad':'شیخ حماد',
 'Shah Beg':'شاہ بیگ','Jam Feroz':'جام فیروز','Shah Husain':'شاہ حسین','Couto':'کوتو','Isa Khan':'عیسیٰ خان','Tughral Beg':'طغرل بیگ','Akbar':'اکبر','Khan-i-Khanan':'خانِ خاناں','Jani Beg':'جانی بیگ',
 'Shurfa Khan':'شرفہ خان','Shah Jahan':'شاہ جہاں','Hamilton':'ہیملٹن','Hughes':'ہیوز','Postans':'پوسٹنز','Bhambore':'بھنبھور','UNESCO':'یونیسکو','Dawn':'ڈان',"'Afif":'عفیف','Firoz Shah':'فیروز شاہ','Raverty':'رورٹی','Mecca':'مکہ'}

def load_units():
    units=[]; sec='COLD OPEN'
    for ln in open(os.path.join(EP,'SCRIPT_v6_READ.md'),encoding='utf-8'):
        ln=ln.rstrip('\n')
        m=re.match(r'\*\*\[(Q\w*|COLD OPEN)',ln)
        if m: sec=m.group(1); continue
        if ln.startswith('**[COLD'): sec='COLD OPEN'; continue
        if not ln.strip() or ln[0] in '#-*>[' or ln.startswith('Beat') or ln.startswith('Language') or ln.startswith('Cut first'): continue
        for s in re.split(r'(?<=[۔؟?!])\s*', ln.replace('**','')):
            s=s.strip()
            if len(norm(s).split())>=2: units.append({'sec':sec,'text':s})
    return units

def silences(audio, out):
    p=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',audio,'-af','silencedetect=noise=-38dB:d=0.45','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',p)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',p)]
    rows=list(zip(st,en)); 
    with open(os.path.join(out,'pauses.csv'),'w',newline='') as f:
        w=csv.writer(f); w.writerow(['start_s','end_s','len_s']); [w.writerow([round(a,2),round(b,2),round(b-a,2)]) for a,b in rows]
    return rows

def run_asr(audio,out):
    from faster_whisper import WhisperModel
    wav=os.path.join(out,'vo16k.wav'); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',audio,'-ar','16000','-ac','1',wav],check=True)
    m=WhisperModel('medium',device='cpu',compute_type='int8',cpu_threads=os.cpu_count() or 4)
    import wave,numpy as np
    wf=wave.open(wav); arr=np.frombuffer(wf.readframes(wf.getnframes()),dtype=np.int16).astype(np.float32)/32768
    seg,_=m.transcribe(arr,language='ur',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    res=[{'start':s.start,'end':s.end,'text':s.text,'words':[{'w':w.word,'s':w.start,'e':w.end} for w in (s.words or [])]} for s in seg]
    json.dump(res,open(os.path.join(out,'asr.json'),'w'),ensure_ascii=False); return res

def align_words(ref, hyp):
    """ref: list of normalised script words; hyp: list of normalised ASR words. Returns idx map ref->hyp or None."""
    n,m=len(ref),len(hyp); G=-0.35
    import numpy as np
    S=np.zeros((n,m),dtype=np.float32)
    for i,r in enumerate(ref):
        for j in range(m): S[i,j]=fuzz.ratio(r,hyp[j])/100.0
    S=np.where(S>=0.62,S*2-0.6,-0.7)  # reward good matches, penalise bad
    D=np.zeros((n+1,m+1),dtype=np.float32); T=np.zeros((n+1,m+1),dtype=np.int8)
    D[:,0]=np.arange(n+1)*G; D[0,:]=np.arange(m+1)*G; T[:,0]=1; T[0,:]=2
    for i in range(1,n+1):
        Di=D[i]; Dp=D[i-1]
        for j in range(1,m+1):
            a=Dp[j-1]+S[i-1,j-1]; b=Dp[j]+G; c=Di[j-1]+G
            if a>=b and a>=c: Di[j]=a; T[i,j]=0
            elif b>=c: Di[j]=b; T[i,j]=1
            else: Di[j]=c; T[i,j]=2
    i,j=n,m; mp=[None]*n
    while i>0 and j>0:
        t=T[i,j]
        if t==0:
            if S[i-1,j-1]>0: mp[i-1]=j-1
            i-=1; j-=1
        elif t==1: i-=1
        else: j-=1
    return mp

def interp(times):
    """times: list of float|None -> fill None by linear interpolation."""
    n=len(times); idx=[i for i,t in enumerate(times) if t is not None]
    if not idx: return [0.0]*n
    out=list(times)
    for i in range(n):
        if out[i] is None:
            l=max([k for k in idx if k<i],default=None); r=min([k for k in idx if k>i],default=None)
            if l is None: out[i]=times[r]
            elif r is None: out[i]=times[l]
            else: out[i]=times[l]+(times[r]-times[l])*(i-l)/(r-l)
    return out

def fmt(t): return f'{int(t//60):02d}:{t%60:05.2f}'

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--audio'); ap.add_argument('--asr-json'); ap.add_argument('--out',default='vo_alignment'); a=ap.parse_args()
    os.makedirs(a.out,exist_ok=True)
    if a.asr_json: asr=json.load(open(a.asr_json,encoding='utf-8'))
    elif a.audio: asr=run_asr(a.audio,a.out)
    else: sys.exit('give --audio or --asr-json')
    audio=a.audio
    pauses=silences(audio,a.out) if audio and os.path.exists(audio) else []
    hw=[w for s in asr for w in s['words']]
    hyp=[norm(w['w']) for w in hw]; keep=[k for k,h in enumerate(hyp) if h]; hw=[hw[k] for k in keep]; hyp=[hyp[k] for k in keep]
    units=load_units()
    ref=[];owner=[]
    for u,un in enumerate(units):
        for w in norm(un['text']).split(): ref.append(w); owner.append(u)
    mp=align_words(ref,hyp)
    matched=sum(1 for x in mp if x is not None)
    st=interp([hw[j]['s'] if j is not None else None for j in mp]); en=interp([hw[j]['e'] if j is not None else None for j in mp])
    for u,un in enumerate(units):
        ix=[i for i,o in enumerate(owner) if o==u]
        un['start']=min(st[i] for i in ix); un['end']=max(en[i] for i in ix); un['match']=sum(1 for i in ix if mp[i] is not None)/len(ix)
    # make starts monotone
    for k in range(1,len(units)):
        if units[k]['start']<units[k-1]['start']: units[k]['start']=units[k-1]['start']
    total=hw[-1]['e'] if hw else 0
    with open(os.path.join(a.out,'SEGMENTS.csv'),'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['unit','section','start_s','end_s','match_ratio','text'])
        for k,un in enumerate(units): w.writerow([k+1,un['sec'],round(un['start'],2),round(un['end'],2),round(un['match'],2),un['text']])
    # scenes
    spec=[]
    for ln in open(os.path.join(EP,'BUILD_SPEC.md'),encoding='utf-8'):
        if re.match(r'\|\s*S\d\d\s*\|',ln):
            c=[x.strip() for x in ln.strip().strip('|').split('|')]
            if len(c)>=5: spec.append({'id':c[0],'est':c[1],'anchor':c[2],'visual':c[3],'type':c[4],'motion':c[5] if len(c)>5 else ''})
    def est(s):
        m=re.match(r'(\d+):(\d+)',s); return int(m.group(1))*60+int(m.group(2)) if m else None
    est_total=est(spec[-1]['est'])+25 if spec else total
    scale=total/est_total if est_total else 1
    uwords=[norm(u['text']) for u in units]
    pos=0; warns=[]
    for sc in spec:
        anc=sc['anchor']
        for k,v in LAT.items(): anc=anc.replace(k,v)
        an=norm(re.sub(r'[A-Za-z\'\-\.…]+',' ',anc))
        best=(0,None)
        if len(an.split())>=2:
            for u in range(pos,min(len(units),pos+12)):
                r=fuzz.partial_ratio(an,uwords[u])
                if r>best[0]+0.1: best=(r,u)
        e=est(sc['est']); e=e*scale if e is not None else None
        if best[1] is not None and best[0]>=72:
            u=best[1]; sc['start']=units[u]['start']; sc['how']=f'anchor {best[0]:.0f}%'; pos=u
        else:
            if e is None: e=units[pos]['start']
            u=min(range(pos,len(units)),key=lambda k:abs(units[k]['start']-e)); sc['start']=units[u]['start']; sc['how']='est-snap'; pos=u
            warns.append(f"{sc['id']}: no reliable anchor, snapped to sentence {u+1} near scaled estimate")
        sc['unit']=u+1
    # unanchored scenes: spread between neighbouring anchored scenes by spec-estimate proportion, snapped to sentence starts
    anch=[k for k,sc in enumerate(spec) if sc['how'].startswith('anchor')]
    for a_,b_ in zip([-1]+anch,anch+[len(spec)]):
        run=list(range(a_+1,b_))
        if not run: continue
        t0=spec[a_]['start'] if a_>=0 else 0.0; t1=spec[b_]['start'] if b_<len(spec) else total
        e0=est(spec[a_]['est']) if a_>=0 else 0; e1=est(spec[b_]['est']) if b_<len(spec) else est_total
        for k in run:
            ek=est(spec[k]['est']); fr=(ek-e0)/max(1,(e1-e0)) if ek is not None else (run.index(k)+1)/(len(run)+1)
            tt=t0+(t1-t0)*min(max(fr,0),1)
            cand=[u['start'] for u in units if t0<u['start']<t1]
            spec[k]['start']=min(cand,key=lambda x:abs(x-tt)) if cand else tt
            spec[k]['unit']=1+max([i for i,u in enumerate(units) if u['start']<=spec[k]['start']],default=0)
    # snap to pauses & enforce order
    for sc in spec:
        near=[p for p in pauses if abs(p[1]-sc['start'])<=0.35]
        if near: sc['start']=min(near,key=lambda p:abs(p[1]-sc['start']))[1]-0.05
    for k in range(1,len(spec)):
        if spec[k]['start']<=spec[k-1]['start']+0.8: spec[k]['start']=spec[k-1]['start']+0.8
    spec[0]['start']=max(0.0,min(spec[0]['start'],0.3)) if spec else 0
    for k,sc in enumerate(spec): sc['end']=spec[k+1]['start'] if k+1<len(spec) else total
    with open(os.path.join(a.out,'SCENE_TIMING.csv'),'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['scene','start_s','end_s','dur_s','start_tc','anchor_unit','method','type','motion','anchor','visual'])
        for sc in spec: w.writerow([sc['id'],round(sc['start'],2),round(sc['end'],2),round(sc['end']-sc['start'],2),fmt(sc['start']),sc['unit'],sc['how'],sc['type'],sc['motion'],sc['anchor'],sc['visual']])
    with open(os.path.join(a.out,'TIMELINE.md'),'w',encoding='utf-8') as f:
        f.write(f'# Ep 3 timeline from the recorded voice-over (total {fmt(total)})\n\nEach row: when to show the scene, what the narrator is saying, what to put there.\n\n| Scene | Start | Dur | Narrator says (script sentence) | Visual / asset slot | Type |\n|---|---|---|---|---|---|\n')
        for sc in spec:
            txt=' '.join(u['text'] for u in units[sc['unit']-1:sc['unit']+1])[:140]
            f.write(f"| {sc['id']} | {fmt(sc['start'])} | {sc['end']-sc['start']:.1f}s | {txt} | {sc['visual']} | {sc['type']} |\n")
    lo=[u for u in units if u['match']<0.5]
    with open(os.path.join(a.out,'ALIGN_REPORT.md'),'w',encoding='utf-8') as f:
        f.write(f'# Alignment report\n- audio length: {fmt(total)} · script sentences: {len(units)} · script words: {len(ref)}\n- word match rate: {matched/len(ref):.0%}\n- sentences with <50% word match (check by ear): {len(lo)}\n')
        for u in lo: f.write(f"  - {fmt(u['start'])} [{u['sec']}] {u['text'][:90]}\n")
        f.write('- scene warnings:\n'); [f.write(f'  - {w}\n') for w in warns]
    print('words matched',matched,'/',len(ref),'| sentences',len(units),'| scenes',len(spec),'| total',fmt(total))
if __name__=='__main__': main()
