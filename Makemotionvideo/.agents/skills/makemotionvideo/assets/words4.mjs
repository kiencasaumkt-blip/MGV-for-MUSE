// Deterministic word and phrase entrances. Use the same integer tf as seek2mp4.
const clamp=x=>Math.min(1,Math.max(0,x));
export function words4(root,cues) {
  if(!root)throw Error('Missing text parent');
  const ids=new Set();
  const nodes=cues.map(c=>{
    if(!c.id||ids.has(c.id)||!c.text?.trim()||!Number.isInteger(c.at)||!Number.isInteger(c.out)||c.at>=c.out)throw Error('Check cue '+c.id);
    ids.add(c.id);
    const span=document.createElement('span');
    span.dataset.sfxId=c.id;
    span.dataset.sfx=c.mode??'auto';
    span.textContent=c.text;span.className='mmv-word '+(c.className||'');
    Object.assign(span.style,{display:c.block?'block':'inline-block',opacity:'0',whiteSpace:'pre-line',position:'relative',verticalAlign:'baseline'});
    if(c.beforeBreak)root.append(document.createElement('br'));
    root.append(span);
    if(!c.block&&!c.tight)root.append(document.createTextNode(' '));
    return [span,c];
  });
  return tf=>{
    for(const [el,c] of nodes) {
      const inP=clamp((tf-c.at+1)/(c.duration??6)),outP=clamp((tf-c.out+4)/4);
      const k=(1-inP)**3,opacity=(1-k)*(1-outP);
      el.style.opacity=String(opacity);
      el.style.visibility=opacity>0?'visible':'hidden';
      el.style.transform='translate3d(0,'+(k*(c.y??28)-10*outP)+'px,0) scale('+(1-.045*k)+')';
      const blur=7*k+4*outP;
      el.style.filter=blur>.08?'blur('+blur+'px)':'none';
    }
  };
}
