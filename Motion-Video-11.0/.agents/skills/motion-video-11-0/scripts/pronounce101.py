"""Canonicalize speech before alignment. Keep Fish tags out of alignment."""
import re
def normalize(x):
    rules={'Muse':'Miu','email':'i meo','token':'tô ken'}
    if re.search(r'\bacc die\b',x['tts'],re.I) and not any(k.lower()=='acc die' for k in x.get('pronounce101',{})):raise ValueError('Rewrite Acc die according to intended meaning before synthesis')
    rules.update(x.get('pronounce101',{}))
    for term in sorted(rules,key=len,reverse=True):
        spoken=rules[term]
        if not spoken.strip():raise ValueError('Empty pronunciation')
        pat=r'(?<!\w)'+re.escape(term)+r'(?!\w)'
        if not re.search(pat,x['tts'],re.I):continue
        for key in ('tts','stress'):x[key]=re.sub(pat,lambda m:spoken,x[key],flags=re.I)
        if term.lower() in ('muse','email','token'):x.setdefault('spellings',{}).setdefault(spoken,term)
    if re.search(r'acting99|nói liền hơi|nhấn vào từ|giọng nữ hà nội',x['tts'],re.I):raise ValueError('Remove acting instructions from tts')
