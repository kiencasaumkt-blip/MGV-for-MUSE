"""Validate the per-grapheme timeline and export two alternatives for CapCut."""
import json,unicodedata
from pathlib import Path
def clock(f):
    ms=round(f*1000/30);s,ms=divmod(ms,1000);m,s=divmod(s,60);h,m=divmod(m,60)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'
def srt(rows):
    return '\n\n'.join(f'{i}\n{clock(a)} --> {clock(b)}\n{text}' for i,(a,b,text) in enumerate(rows,1))+'\n'
def audit(pages,font,cs,n):
    if not pages or font not in ('ThanMD','Manrope preview'):raise ValueError('Use current subtitles6.mjs and licensed font or CapCut path')
    expected=[(w['text'],w['at']) for c in cs for w in c['subtitle_words']]
    observed=[];rows=[];short=[];prefix={};last=0
    for p in pages:
        ws=p['words'];a,b=p['at'],p['out']
        if not (1<=len(ws)<=5 and last<=a<b<=n and a==ws[0]['at']):raise ValueError('Bad page '+p['id'])
        last=b;line=''
        for i,w in enumerate(ws):
            observed.append((w['text'],w['at']))
            next_at=ws[i+1]['at'] if i+1<len(ws) else b
            typed=w['typed'];token=w['text']
            if not (w['at']+len(typed)<=next_at and typed[-1]==token and all(t and token.startswith(t) for t in typed)):raise ValueError('Bad reveal '+token)
            if any(not y.startswith(x) or x==y for x,y in zip(typed,typed[1:])):raise ValueError('Non-monotonic reveal')
            if any(unicodedata.category(token[len(t)]).startswith('M') for t in typed[:-1]):raise ValueError('Split diacritic')
            for j,part in enumerate(typed):
                f=w['at']+j;end=next_at if j==len(typed)-1 else f+1
                text=(line+' '+part).strip()
                rows.append((f,end,text))
                for u in range(f,end):prefix[u]=text
            line=(line+' '+token).strip()
        short.append((a,b,line))
    if observed!=expected:raise ValueError('Subtitle order or word onset mismatch')
    folder=Path('review');folder.mkdir(exist_ok=True)
    for name,items in [('CapCut-ThanMD',short),('CapCut-typed',rows)]:
        (folder/(name+'.srt')).write_text(srt(items),encoding='utf-8-sig')
    report=dict(font=font,words=len(expected),pages=len(short),steps=len(rows),max_words=max(len(p['words']) for p in pages),bottom=1394,center=540,fill="#FFFFFF",slant_deg=10,background=False,shadow_em=[[.064,.086,.205,.98],[.064,.086,.185,.87]])
    (folder/'subtitles6.json').write_text(json.dumps(dict(report,pages_data=pages),indent=2,ensure_ascii=False),encoding='utf8')
    print('Subtitle audit',report)
    return report,prefix
