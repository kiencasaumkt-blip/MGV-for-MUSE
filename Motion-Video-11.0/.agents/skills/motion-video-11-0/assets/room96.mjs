// Lighting plates are cached separately from camera-projected art. Absolute frame seeks.
export function room96(scene,plan){
 const stops=plan.rooms96;
 if(!stops?.length)return ()=>{};
 const seen=new Set();
 const rooms=stops.map((r,i)=>{
  const {at,x,y,mode}=r;
  if(!Number.isInteger(at)||(!i?at!==0:at<=stops[i-1].at)||at>=plan.frames||![x,y].every(v=>Number.isFinite(v)&&v>=0&&v<=100))throw Error('Invalid rooms96 '+i);
  const id=[mode,x,y].join('/');if(seen.has(id))throw Error('Duplicate set '+id);seen.add(id);
  const point=x+'% '+y+'%',side=x>50?1:-1;
  const base={
   pool:'radial-gradient(ellipse 70% 49% at '+point+',#fffefa 0%,#f7f5f2 23%,#d2cfce 70%,#bdb9b8 112%)',
   rim:'radial-gradient(ellipse 53% 48% at '+point+',#fff 3%,#f5f3f2 24%,#cac7c6 72%,#afa9a9 122%)',
   slit:'linear-gradient('+(side>0?132:48)+'deg,#fafaf800 34%,#fff9 49%,#fdfaf023 62%,#2624280a 76%),radial-gradient(ellipse at '+point+',#fdfbf8,#d9d6d4 52%,#b8b5b5)',
   stage:'radial-gradient(ellipse 65% 43% at '+point+',#fffdfa 5%,#e9e6e3 45%,#c9c6c5 86%,#bcb9b8 120%)',
   night:'radial-gradient(ellipse at '+point+',#625958,#242329 52%,#09090b)'
  }[mode];
  if(!base)throw Error('Invalid lighting mode '+mode);
  const n=document.createElement('div');n.setAttribute('aria-hidden','true');
  n.style.cssText='position:absolute;inset:-5%;pointer-events:none;background:'+base;
  scene.insertBefore(n,scene.querySelector('.grain'));return {...r,n,side};
 });
 return f=>{
  for(let i=0;i<rooms.length;i++){
   const r=rooms[i],next=rooms[i+1],u=Math.max(0,Math.min(1,(f-r.at)/Math.max(1,r.blend??12)));
   if((i&&f<r.at)||(next&&f>=next.at+(next.blend??12))){r.n.style.display='none';continue}
   r.n.style.display='block';r.n.style.opacity=i?String(u*u*(3-2*u)):'1';
   r.n.style.transform='translate3d('+r.side*26*Math.sin((f-r.at)*.018)+'px,'+17*Math.sin(f*.024)+'px,0)';
  }
 };
}
export function shade96(n,c,side,f){
 if(c.shadowOnly81||c.style?.includes('ghost'))return;
 if(c.kind==='image'){
  if(c.proof8||c.material8==='proof')return;
  const h=c.shadow98?.height??.5, softness=c.shadow98?.softness??1;
  if(!(h>=0&&h<=1&&softness>=.6&&softness<=1.6))throw Error('Invalid shadow98 '+c.id);
  const x=side*(9+37*h+2*Math.sin(f*.032)), y=12+41*h;
  const cast=x+'px '+y+'px '+(8+27*h)*softness+'px rgba(21,18,23,'+(.32-.12*h)+')';
  const contact=side*1.5+'px '+(2+5*h)+'px '+(2+4*h)+'px rgba(10,10,12,'+(.48-.34*h)+')';
  n.style.setProperty('--cast98',cast);n.style.setProperty('--contact98',contact);
  if(!n.style.filter.includes('drop-shadow')&&c.shadow!==false)n.style.filter+=' drop-shadow('+cast+') drop-shadow('+contact+')';
 }else if(c.kind==='type'){
  const a=c.size>=90?1:c.size>=50?.6:.22;
  n.style.textShadow=side*a+'px '+2*a+'px '+3*a+'px #1011144a,'+side*7*a+'px '+12*a+'px '+21*a+'px #14161a40';
 }else if(['disk','ring','rect','rule'].includes(c.kind)){
  n.style.boxShadow='inset 0 2px 3px #ffffff42,'+side*6+'px 10px 18px #21121730';
 }
}
