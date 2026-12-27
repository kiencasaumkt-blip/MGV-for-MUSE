// All positions are absolute frame functions. Neither CSS timers nor audio drive the animation.
const clamp=x=>Math.min(1,Math.max(0,x));
const ease=t=>1-(1-clamp(t))**3;
const duration={fade:7,lift:9,slide:8,focus:9,punch:7,settle:10,wipe:9,zoom:8,tilt:9};
function choose(c,i){
 if(c.fx)return c.fx;
 if(/\b(sub|eyebrow|label)\b/i.test(c.className||''))return 'fade';
 if(c.role==='hook'||/\bhot\b/.test(c.className||''))return 'punch';
 if(c.role==='price'||/\bbig-num\b/.test(c.className||''))return 'settle';
 if(c.role==='cta')return 'zoom';
 if(c.role==='proof')return 'wipe';
 if(c.role==='question'||c.role==='reveal')return 'focus';
 if(c.role==='step')return 'slide';
 return i===0?'lift':c.block?'lift':'fade';
}
export function words4(root,cues){
 if(!root||root.closest('.mgv-caption,[data-mgv-caption]'))throw Error('Use words4 for upper titles only');
 const ids=new Set();
 const nodes=cues.map((c,i)=>{
  const fx=choose(c,i);
  if(!Object.hasOwn(duration,fx)||!c.id||ids.has(c.id)||!c.text?.trim()||!Number.isInteger(c.at)||!Number.isInteger(c.out)||c.at<0||c.out<=c.at)throw Error('Bad title cue '+c.id);
  ids.add(c.id);
  const el=document.createElement('span');
  el.dataset.sfxId=c.id;el.dataset.sfx=c.mode??'auto';el.dataset.titleFx=fx;
  el.textContent=c.text;el.className='mmv-word '+(c.className||'');
  Object.assign(el.style,{display:c.block?'block':'inline-block',whiteSpace:'pre-line',position:'relative',verticalAlign:'baseline',visibility:'hidden',transformOrigin:c.origin||'left 60%'});
  if(c.beforeBreak)root.append(document.createElement('br'));
  root.append(el);if(!c.block&&!c.tight)root.append(document.createTextNode(' '));
  const len=c.out-c.at,enter=Math.min(Math.max(1,c.duration??duration[fx]),Math.max(1,Math.floor(len*.55)));
  return {el,c,fx,enter,exit:Math.min(c.exitFrames??4,Math.floor(len*.22))};
 });
 return tf=>{
  const f=Math.floor(tf);
  for(const {el,c,fx,enter,exit} of nodes){
   const s=el.style;if(f<c.at||f>=c.out){s.visibility='hidden';continue}
   const t=clamp((f-c.at+1)/enter),q=1-ease(t),leave=exit?clamp((f-c.out+exit)/exit)**2:0;
   let x=0,y=0,z=1,deg=0,blur=0,clip='none',alpha=1-q;
   switch(fx){
    case 'lift':y=(c.y??32)*q;clip=t===1?'none':'inset(-20% -20% '+(82*q)+'% -20%)';break;
    case 'slide':x=(c.fromRight?1:-1)*44*q;blur=2*q;break;
    case 'focus':blur=8*q;z=1+.038*q;break;
    case 'zoom':z=1-.105*q;break;
    case 'tilt':deg=-3*q;y=15*q;break;
    case 'punch':z=t<.62?.855+.177*ease(t/.62):1+.032*(1-ease((t-.62)/.38));blur=3*q;break;
    case 'settle':y=t<.60?24-28*ease(t/.60):-4*(1-ease((t-.60)/.40));z=1-.035*q;break;
    case 'wipe':clip=t===1?'none':'inset(-25% '+(100*q)+'% -25% -15%)';break;
   }
   s.visibility='visible';s.opacity=String(alpha*(1-leave));
   s.transform='translate3d('+x+'px,'+(y-7*leave)+'px,0) scale('+z+') rotate('+deg+'deg)';
   s.filter=blur>.12?'blur('+blur+'px)':'none';s.clipPath=clip;
  }
 };
}
