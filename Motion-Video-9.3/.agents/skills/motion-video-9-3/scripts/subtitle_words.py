"""Vietnamese captions. The approved spoken line owns text. ASR owns timing only."""
import re,unicodedata,math
from difflib import SequenceMatcher
def norm(x):return re.sub(r'[^\w]','',unicodedata.normalize('NFC',x).casefold())
def parts(text):
    w=[];prefix=''
    for x in unicodedata.normalize('NFC',re.sub(r'\[[^]]*\]','',text)).split():
        if norm(x):w.append(prefix+x);prefix=''
        elif w:w[-1]+=x
        else:prefix+=x
    return w
def clean(words):return [w for w in words if norm(w['text'])]
def need_force(s,words):
    return [norm(x) for x in parts(s['tts'])]!=[norm(w['text']) for w in clean(words)]
def align_line(s,words,forced,duration):
    src=parts(s['tts']);n=len(src);base=[norm(x) for x in src]
    if not n:raise ValueError('No spoken words '+s['id'])
    a=clean(words);b=clean(forced)
    times=[None]*n;why=['unresolved']*n
    def place(i,start,end,how):
        if 0<=start<duration and end>start:
            times[i]=(start,min(duration,end));why[i]=how
    # Match the written words to the recognized sounds before considering a forced timestamp.
    for tag,i,j,u,v in SequenceMatcher(None,base,[norm(w['text']) for w in a],autojunk=False).get_opcodes():
        if tag=='equal':
            for k,w in enumerate(a[u:v],i):place(k,w['start'],w['end'],'asr')
        elif tag=='replace' and j-i==v-u:
            for k,w in enumerate(a[u:v],i):place(k,w['start'],w['end'],'substitution')
    for m in SequenceMatcher(None,base,[norm(w['text']) for w in b],autojunk=False).get_matching_blocks():
        for k in range(m.size):
            i=m.a+k;w=b[m.b+k]
            if times[i] is None:place(i,w['start'],w['end'],'forced')
    if 'word_ms' in s:
        ms=s['word_ms']
        if len(ms)!=n or any(not 0<=x<duration*1000 for x in ms) or any(y<=x for x,y in zip(ms,ms[1:])):raise ValueError('Invalid word_ms '+s['id'])
        times=[(x/1000,ms[i+1]/1000 if i+1<n else duration) for i,x in enumerate(ms)]
        why=['manual']*n
    if not any(times):raise ValueError('No word anchors for '+s['id']+' — rerun voice.py with alignment or supply word_ms')
    # Repair only isolated unmatched regions. Keep every written token and flag for review.
    for i in range(n):
        if times[i] is None:
            j=next((q for q in range(i+1,n) if times[q]),n)
            lo=times[i-1][1] if i else 0
            hi=times[j][0] if j<n else duration
            if hi<=lo:lo=times[i-1][0] if i else 0
            step=max(.001,(hi-lo)/(j-i))
            for k in range(i,j):times[k]=(lo+(k-i)*step,lo+(k-i+1)*step);why[k]='review'
    # An alias is a spelling equivalence, never a summary. Allow a single displayed token.
    aliases={'ây pi ai':'API','ây ai':'AI','tô ken':'token'}
    aliases.update(s.get('spellings',{}))
    rules=sorted([([norm(z) for z in k.split()],v) for k,v in aliases.items()],key=lambda p:-len(p[0]))
    out=[];i=0
    while i<n:
        count=1;label=src[i]
        for pat,repl in rules:
            if pat and base[i:i+len(pat)]==pat and all(not re.search(r'[,.:;!?…]$',z) for z in src[i:i+len(pat)-1]):
                if not norm(repl) or re.search(r'\s|[\[\]<>]',repl):raise ValueError('spellings must map to one written term')
                count=len(pat)
                label=re.match(r'^\W*',src[i]).group()+repl+re.search(r'\W*$',src[i+count-1]).group()
                break
        out.append(dict(text=label,source=src[i:i+count],start=times[i][0],end=times[i+count-1][1],method=why[i:i+count]))
        i+=count
    return out
def absolute(row,offset,duration):
    a=round(offset*30);b=round((offset+duration)*30)
    if b-a<len(row):raise ValueError('Too many words for available frames. Retake at a slower pace.')
    prev=a-1
    for j,w in enumerate(row):
        f=round((offset+w['start'])*30)
        w['at']=max(prev+1,min(f,b-len(row)+j))
        if abs(w['at']-f)>1:w['method'].append('review')
        w['start']=round(offset+w['start'],4);w['end']=round(offset+w['end'],4)
        prev=w['at']
    return row
