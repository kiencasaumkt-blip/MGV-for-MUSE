import {room96,shade96} from './room96.mjs';
import {relight8} from './relight8.mjs';
// 1080 x 1920. Continuous frame time for the art, integer frame time for subtitles.
const sat=x=>Math.max(0,Math.min(1,x)),mix=(a,b,t)=>a+(b-a)*t;
// Eased endpoints and monotone, velocity-continuous pass-through at intermediate keys.
const curve=(t,m)=>m==='linear'?t:t*t*(3-2*t)+(m==='out'?2.1:m==='in'?-2.1:0)*t*t*(1-t)*(1-t);
const defaults={x:540,y:926,z:0,scale:1,rx:0,ry:0,rz:0,opacity:1,blur:0,radius:0};
function track(keys,base={}){
 let prev={...defaults,...base},last=-Infinity;
 const a=keys.map(x=>{
  if(!Number.isFinite(x.f)||x.f<=last)throw Error('Check keyframe order');
  last=x.f;prev={...prev,...x,ease:x.ease||'smooth',stop:x.stop===true};return prev
 });
 if(!a.length)throw Error('Missing keys');
 const fields=Object.keys(defaults);
 const slopes=a.map((k,i)=>{
  const l=a[i-1],r=a[i+1],s={};
  if(!l||!r||k.stop||k.ease!=='smooth'||r.ease!=='smooth')return s;
  const u=k.f-l.f,v=r.f-k.f;
  for(const p of fields){
   const left=(k[p]-l[p])/u,right=(r[p]-k[p])/v;
   if(left*right>0)s[p]=3*(u+v)/((2*v+u)/left+(v+2*u)/right);
  }
  return s;
 });
 return f=>{
  const k=a.findIndex(x=>x.f>=f);
  if(k<0)return a.at(-1);if(!k)return a[0];
  const l=a[k-1],r=a[k],h=r.f-l.f,u=sat((f-l.f)/h),t=curve(u,r.ease),v={};
  for(const p of fields){
   v[p]=mix(l[p],r[p],t);
   if(r.ease==='smooth')v[p]+=h*u*(1-u)*((1-u)*(slopes[k-1][p]||0)-u*(slopes[k][p]||0));
  }
  return v;
 }
}
function el(parent,cls,tag='div'){
 const n=document.createElement(tag);n.className=cls;parent.append(n);return n;
}
function transform(t){
 const z=Math.min(1110,t.z);
 return 'translate3d('+(t.x-540)+'px,'+(t.y-960)+'px,'+z+'px) translate(-50%,-50%) rotateX('+t.rx+'deg) rotateY('+t.ry+'deg) rotateZ('+t.rz+'deg) scale('+t.scale+')';
}
function paint(n,t,focus,opt,opacity,speed=0){
 const img=opt.kind==='image',txt=opt.kind==='type';
 const gain=opt.blurGain??(img?1.3:txt?1.24:1);

 const threshold=opt.tolerance??(img?74:85);
 const easeFocus=curve(sat((opacity-.64)/.26))*curve(sat((6-speed)/4))*curve(sat((1.2-t.blur)/1.2));
 const defocus=Math.max(0,Math.abs(t.z-focus)-threshold-(opt.tolerance==null?easeFocus*(img?41:50):0))*(opt.dof??(img?.029:.025));
 const moving=img?Math.min(8,Math.max(0,speed-7)*.092):txt?Math.min(6,Math.max(0,speed-10)*.063):0;
 const b=(t.mask81??1)*Math.min(img?42:txt?35:24,(Math.max(0,t.blur)+defocus)*gain+moving*(opt.velocityBlur??1));
 n.style.transform=transform(t);n.style.opacity=String(sat(opacity));
 n.style.filter=(opt.mono?'grayscale(1) ':'')+((opt.shadow??img)&&!opt.proof8&&opt.material8!=='proof'?'drop-shadow(var(--cast98, 13px 25px 19px #15171b38)) drop-shadow(var(--contact98, 0 5px 4px #11141a52)) ':'')+(b>.15?'blur('+b.toFixed(2)+'px)':'');
}
// A continuous motion clock. The derivative rises by at most 16% around cuts.
// Integrate a raised cosine. No per-shot resets, jitter, dwell or frame-count dependence.
export function flow71(frame,cuts=[]){
 let time=frame;
 for(let i=0;i<cuts.length;i++){
  const cut=cuts[i],w=Math.min(11,(cut-(cuts[i-1]??0))*.5,((cuts[i+1]??Infinity)-cut)*.5);
  if(w<=0)continue;
  const u=Math.max(-1,Math.min(1,(frame-cut)/w));
  time+=.08*w*(u+1+Math.sin(Math.PI*u)/Math.PI);
 }
 const t=time*Math.PI/118;
 return {time,x:32*Math.sin(t),y:22*Math.cos(t),zoom:1+.007*Math.sin(.71*t)};
}
// 8.1. Separate the art transform from the camera. No fade gates or CSS timers.
// 8.1 expressive edit. All procedural choices depend on the art plan, never playback order.
const specials81=['wipe','iris','fold'];
function enrich81(plan){
 const layers=plan.layers.map(c=>({...c,travel81:{...c.travel81}}));
 const end=plan.frames??Math.max(...layers.map(c=>c.out));
 const proof=c=>c.proof8||c.material8==='proof';
 const eligible=layers.filter(c=>!proof(c)&&!c.silent&&!c.style?.includes('ghost')&&!c.style?.includes('folio')&&['image','type','rect','disk','ring'].includes(c.kind));
 const budget=Math.floor(eligible.reduce((n,c)=>n+1+(c.out<end?1:0),0)*.15);
 const specialCount=()=>eligible.reduce((n,c)=>n+['enter','exit'].filter(k=>specials81.includes(c.travel81[k])).length,0);
 if(specialCount()>Math.max(1,budget))throw Error('Reduce special entrances/exits to <=15% of main actions');
 const pics=eligible.filter(c=>c.kind==='image'&&c.shadow!==false&&!c.crop&&c.out-c.at>=45);
 const allText=eligible.filter(c=>c.kind==='type'&&c.out-c.at>=36).sort((a,b)=>a.at-b.at);
 if(plan.accents81!==false){
  if(!specialCount()&&budget){
   const choices=allText.filter(c=>c.at>=20&&!c.travel81.enter);
   let last=-200;
   for(const c of choices){
    if(c.at-last<150||specialCount()>=budget)continue;
    c.travel81.enter=['wipe','fold','iris'][specialCount()%3];last=c.at;
   }
  }
  if(plan.autoCast97===true&&!pics.some(c=>c.longShadow81)&&pics.length){
   let last=-300;
   for(const c of pics){
    if(c.longShadow81===false||c.at-last<240||c.out-c.at<54)continue;
    c.longShadow81=true;last=c.at;
   }
  }
  if(end>=145&&!layers.some(c=>c.shadowOnly81||c.style?.includes('ghost'))){
   const src=allText.find(c=>c.size>=105&&c.text?.trim().split(/\s+/u).length<=3&&c.at<end-45);
   if(src){
    const word=src.text.replace(/[^\p{L}\p{N} ]/gu,'').trim().split(/\s+/u).find(w=>w.length>=2&&w.length<=8);
    if(word){
     const at=Math.min(end-45,Math.max(8,src.out-16));
     layers.push({id:'shade81-'+src.id,kind:'type',text:word.toUpperCase(),style:'tall ghost',order:5,face:'narrow',at,out:at+42,size:295,silent:true,shadowOnly81:true,opacity81:.19,
      travel81:{enter:'wipe',exit:'shrink',inFrames:14,outFrames:15,blurIn:false,blurOut:false},
      keys:[{f:at,x:665,y:904,z:-80,rz:-10},{f:at+41,x:456,y:758,z:-62,rz:-6}]});
    }
   }
  }
 }
 for(const c of layers){
  if(c.shadowOnly81||c.kind==='type'&&c.style?.includes('ghost')){
   if(c.kind!=='type')throw Error('shadowOnly81 expects type '+c.id);
   c.shadowOnly81=true;c.order=Math.min(c.order??5,5);c.silent=true;c.trail=false;c.opacity81=Math.min(.28,c.opacity81??.22);
   if(!c.style?.includes('ghost'))c.style=(c.style||'')+' ghost';
  }
  if(proof(c)){c.longShadow81=false;if(specials81.includes(c.travel81.enter)||specials81.includes(c.travel81.exit))throw Error('Keep proof readable '+c.id)}
 }
 return layers;
}
// Mirrors the final image alpha, including holes. No duplicated image in subtitle or exposure checks.
function cast81(c,n,wrap,side){
 if(c.kind!=='image'||!c.longShadow81||c.shadow===false||c.proof8||c.material8==='proof')return null;
 const opts=c.longShadow81===true?{}:c.longShadow81;
 const length=opts.length??94,alpha=opts.alpha??.23,rise=opts.frames??32;
 if(![length,alpha,rise].every(Number.isFinite)||length<12||length>170||alpha<.04||alpha>.36||rise<15||rise>90)throw Error('Invalid longShadow81 '+c.id);
 const copies=[.48,1].map(step=>{
   const m=n.cloneNode(true);m.classList.remove('art','subject');m.classList.add('projection81');
   m.setAttribute('aria-hidden','true');m.dataset.sfx='ignore';m.style.pointerEvents='none';
   wrap.insertBefore(m,n);return {m,step};
 });
 return (f,a)=>{
   const life=curve(sat((f-c.at)/rise)),phase=(f-c.at)*Math.PI/89;
   const d=length*(.12+.88*life)*(1+.068*Math.sin(phase));
   for(const {m,step} of copies){
    const x=side*d*step*(.76+.08*Math.sin(phase*.8)),y=d*step*.76;
    m.style.transform='translate3d('+x+'px,'+y+'px,0) '+n.style.transform;
    m.style.clipPath=n.style.clipPath;m.style.maskImage=n.style.maskImage;
    m.style.filter='brightness(0) blur('+(6+step*(7+life*8))+'px)';
    m.style.opacity=String(alpha*(step===1?.5:.64)*(.3+.7*life)*a.opacity);
   }
 };
}
function accent81(n,c,wrap,a,f,side){
 const value=a.accent81??0,kind=a.effect81;
 n.style.clipPath='none';n.style.maskImage='none';
 if(value>0){
  if(kind==='iris')n.style.maskImage='radial-gradient(ellipse farthest-corner at center,black '+(100-110*value)+'%,transparent '+(110-110*value)+'%)';
  if(kind==='wipe'){
    const cut=100-value*110,angle=wrap.dataset.phase==='in'?90:270;
    n.style.maskImage='linear-gradient('+angle+'deg,#000 '+cut+'%,transparent '+(cut+10)+'%)';
  }
  if(kind==='fold')n.style.transform+=' rotateX('+(value*90)+'deg) scaleY('+(1-value*.98)+')';
 }
 if(c.shadowOnly81){
  const u=curve(sat((f-c.at)/Math.max(14,(c.out-c.at)*.68)));
  n.style.color='transparent';n.style.webkitTextFillColor='transparent';
  n.style.textShadow=(side*(9+30*u+4*Math.sin(f*.044)))+'px '+(10+43*u)+'px '+(12+10*u)+'px rgba(27,12,12,.94)';
 }
}
function route81(c,n,end){
 const o=c.travel81??{},isPic=['image','host'].includes(c.kind),folio=c.style?.includes('folio');
 const note=c.kind==='type'&&!n.dataset.hero8&&!c.style?.includes('ghost');
 const left=(c.keys?.[0]?.x??c.pose?.x??540)<540;
 const enter=o.enter??(folio||c.kind==='rule'?'top':note&&c.size<=85&&n.offsetWidth<540?(left?'left':'right'):'grow');
 const exit=o.exit??(note&&c.size<=85&&n.offsetWidth<420?(left?'left':'right'):'shrink');
 if(!['left','right','top','bottom','grow',...specials81].includes(enter)||!['left','right','top','bottom','shrink',...specials81].includes(exit))throw Error('Invalid travel81 '+c.id);
 const span=c.out-c.at,ni=o.inFrames??(isPic?37:c.kind==='ring'||c.kind==='rect'?31:enter==='grow'?19:28),no=o.outFrames??(isPic?37:exit==='shrink'?18:27);
 const bi=o.blurIn??(isPic||!!n.dataset.hero8),bo=o.blurOut??(!isPic&&!folio);
 if(![ni,no].every(v=>Number.isFinite(v)&&v>=3)||![bi,bo].every(v=>typeof v==='boolean')||span<4)throw Error('Invalid travel duration / blur '+c.id);
 const pad=o.handles??(isPic&&(c.reveal||c.retire)?12:0);
 if(!(Number.isInteger(pad)&&pad>=0&&pad<=14))throw Error('Invalid handles '+c.id);
 const first=c.at===0?-(enter==="grow"?.52:folio||c.kind==="rule"?.22:.06)*ni:Math.max(0,c.at-pad),last=c.out>=end&&o.finish!==true?Infinity:Math.min(end,c.out+pad)-1;
 const budget=Math.min(1,(Math.min(end,last)-first)*.82/(ni+(isFinite(last)?no:0)));
 const opacity=sat(c.opacity81??Math.max(c.keys?.[0]?.opacity??c.pose?.opacity??1,...(c.keys||[]).map(k=>k.opacity??0)));
 if(!Number.isFinite(opacity)||opacity<=0)throw Error("Layer needs visible ink: "+c.id);
 const info={id:c.id,kind:c.kind,longShadow:!!c.longShadow81,shadowOnly:!!c.shadowOnly81,face:n.dataset.face,enter,exit,first,last,inFrames:ni*budget,outFrames:no*budget,blurIn:bi,blurOut:bo,opacity};
 const w=n.offsetWidth,h=n.offsetHeight;
 // Rounded acceleration and braking with a quiet, near-linear middle.
 const smooth=u=>{
  const ramp=isPic?.125:.215;
  if(u>1-ramp)return 1-smooth(1-u);
  return (u<ramp?u*u/(2*ramp):u-ramp/2)/(1-ramp);
 };
 return {info,apply(wrap,a,f){
  const incoming=f<first+info.inFrames,leaving=f>last-info.outFrames;
  const amount=incoming?1-smooth(sat((f-first)/info.inFrames)):leaving?1-smooth(sat((last-f)/info.outFrames)):0;
  const mode=incoming?enter:exit,blur=incoming?bi:bo;
  const q=1650/(1650-Math.min(1110,a.z)),x=540+(a.x-540)*q,y=921.6+(a.y-921.6)*q;
  const r=Math.hypot(w,h)*Math.abs(a.scale)*q*.56+64;
  const side=mode==='left'||mode==='right',zoom=mode==='grow'||mode==='shrink';
  let dx=zoom?(left?-22:22):side?(mode==='left'?-r-x:1080+r-x):0;
  let dy=zoom?(incoming?44:-35):side?0:mode==='top'?-y-52-r:1920-y+r;
  if(mode==='top'&&(folio||c.kind==='rule'))dy=-y-52-h*.7-16;
  const special=specials81.includes(mode);
  if(special){dx=mode==='wipe'?(incoming?-56:56):0;dy=mode==='fold'?52:mode==='iris'?32:0}
  wrap.style.transformOrigin=x+'px '+y+'px';
  wrap.style.transform=amount?'translate3d('+dx*amount+'px,'+dy*amount+'px,0) scale('+(zoom?1-amount:1)+')':'none';
  wrap.dataset.phase=amount?(incoming?'in':'out'):'read';
  if(!amount)return {...a,opacity};
  const mask=blur?1:1-sat(amount*12);
  return {...a,opacity,effect81:special?mode:null,accent81:special?amount:0,mask81:mask,clear81:!blur,blur:blur?Math.min(14,Math.max(a.blur,amount*(isPic?9:7))):a.blur};
 }};
}
export async function motion7(parent,plan){
 const world=plan.world95? (await import('./world95.mjs')).makeWorld95(plan.world95,plan.frames):null;
 if(world&&!plan.layers.some(c=>c.space95))throw Error('No spatial layers');
 for(const c of plan.layers)if(c.space95&&(!world||!Array.isArray(c.space95)||c.space95.length!==3||!c.space95.every(Number.isFinite)))throw Error('Check space95 '+c.id);
 if(!plan?.layers?.length)throw Error('No art direction');
 const scene=el(parent,'mv7 studio8');
 const light8=plan.lighting8||{};
 if(light8.key?.[0]>.5)scene.classList.add('keyRight8');
 const sizing=[];parent.classList.add('mv7-light');
 const grain=el(scene,'grain','canvas');grain.width=196;grain.height=196;
 const g=grain.getContext('2d'),pix=g.createImageData(196,196);let seed=3017;
 for(let i=0;i<pix.data.length;i+=4){seed=Math.imul(1664525,seed)+1013904223|0;pix.data[i]=pix.data[i+1]=pix.data[i+2]=seed>>>24;pix.data[i+3]=255}
 g.putImageData(pix,0,0);const texture=el(scene,'grain');texture.style.backgroundImage='url('+grain.toDataURL()+')';grain.remove();
 const roomClock=room96(scene,plan);
 const gates98=new Map();
 for(const p of plan.portals98||[]){
  if(!Number.isInteger(p.start)||!Number.isInteger(p.end)||p.start<0||p.end<=p.start||p.end>=plan.frames||!['in','out'].includes(p.mode)||!p.layers?.length)throw Error('Invalid portals98 timing');
  for(const id of p.layers){
   if(!plan.layers.some(c=>c.id===id)||gates98.has(id))throw Error('Invalid portal layer '+id);
   gates98.set(id,p);
  }
 }
 const cuts=[...new Set((plan.cuts71??(plan.rigs71||[]).map(s=>s.in)).filter(x=>x>0))].sort((a,b)=>a-b);
 const warp=f=>flow71(f,cuts).time;
 // Warp both query and knots. Narration anchors retain their exact frame.
 const artTrack=(keys,base)=>{const sample=track(keys.map(k=>({...k,f:warp(k.f)})),base);return f=>sample(warp(f))};
 const focus=artTrack(plan.focus||[{f:0,z:0}]);
 const ids=new Set(), nodes=[],ready=[],bakes97=[];
 const layers81=enrich81(plan);
 for(let c of layers81){
  if(!c.id||ids.has(c.id)||!(c.out>c.at))throw Error('Invalid art layer '+c.id);ids.add(c.id);
  for(const period of [c.reveal,c.retire])if(period&&(!Array.isArray(period)||period.length!==2||!period.every(Number.isFinite)||period[1]<=period[0]))throw Error('Check reveal/retire for '+c.id);
  const gate=gates98.get(c.id),mask=gate?el(scene,'gate98'):null;
  if(mask)mask.style.cssText='position:absolute;inset:0;pointer-events:none;z-index:'+(c.order??10);
  const wrap=el(mask||scene,'plane');wrap.dataset.layer=c.id;wrap.style.zIndex=String(c.order??10);
  const type=c.kind==='type',im=c.kind==='image',n=el(wrap,'art '+(type?'type ':im?'subject ':c.kind+' ')+(c.style||''));
  Object.assign(n.style,{left:'50%',top:'50%',bottom:'auto',right:'auto'});
  if(type){
   if(!c.text?.trim()||!c.size||!c.keys?.length)throw Error('Give each title its own type size and 3D path');
   const roles={lead:['serif',570],aside:['editorial',500],label:['space',700],body:['manrope',450],number:['narrow',640],punch:['viet',800]};
   if(c.role81&&!Object.hasOwn(roles,c.role81)&&c.role81!=='hero')throw Error('Unknown role81 '+c.id);
   const display8=c.role81==='hero'||(c.headline8??(!c.role81&&c.size>=110&&!c.silent&&!c.style?.includes('folio')&&!c.style?.includes('ghost')));
   if(display8){n.dataset.hero8='1';n.dataset.face='poppins';}
   else if(c.role81){
    n.dataset.face=roles[c.role81][0];n.style.fontWeight=String(roles[c.role81][1]);
   }else if(c.face){
    if(!['poppins','manrope','viet','serif','narrow','space','editorial','barlow'].includes(c.face))throw Error('Unknown title face: '+c.face);
    n.dataset.face=c.face;
   }
   if(!n.dataset.face){
    const folio=c.style?.includes('folio');
    n.dataset.face=folio?'space':c.style?.includes('small')?'serif':'manrope';
    n.style.fontWeight=String(folio?700:c.style?.includes('small')?560:460);
   }
   n.textContent=c.text.normalize('NFC');
   if(c.type90!==false && !c.style?.match(/folio|ghost|echo/) && !c.silent){
    const count=Array.from(n.textContent.trim()).length;
    if(display8)c={...c,size:count<=8?112:count<=13?96:84};
    else if(c.style?.includes('small'))c={...c,size:56};
   }
   n.style.fontSize=c.size+'px';
   if(n.dataset.face==='poppins'){
    n.style.fontWeight=String(c.weight===700?700:800);
    ready.push(document.fonts.load('800 100px MV71Viet',n.textContent));
    if(!c.silent)sizing.push({n,c,wrap});
   }else if(c.weight)n.style.fontWeight=c.weight;
   n.dataset.sfxId='title7-'+c.id;n.dataset.sfx=c.silent?'ignore':'auto';
   ready.push(document.fonts.load(getComputedStyle(n).fontStyle+' '+getComputedStyle(n).fontWeight+' '+c.size+'px '+getComputedStyle(n).fontFamily,c.text));
  }else{
   n.style.width=c.w+'px';n.style.height=(c.h??c.w)+'px';
   if(im){
    if(c.contact98&&!c.proof8&&c.material8!=='proof'){
     const [x,y,w]=c.contact98;
     const foot=el(n,'floor98');
     foot.style.cssText='position:absolute;pointer-events:none;z-index:-1;transform:translate(-50%,-50%);left:'+x*100+'%;top:'+y*100+'%;width:'+w*100+'%;height:'+Math.max(8,c.w*w*.095)+'px;background:radial-gradient(ellipse closest-side,rgba(14,12,17,.51),rgba(20,18,22,.22) 49%,transparent 100%)';
    }
    const pic=el(n,'','img');pic.alt='';pic.src=c.src;
    if(c.crop){n.classList.add('crop');pic.style.objectPosition=c.crop}
    bakes97.push(()=>relight8(pic,c,light8));}
   if(c.kind==='host')n.dataset.host=c.id;
  }
  // Cache the end transform of previous shots only for plates surviving the edit.
  const carry=new Map();let dx=0,zoom=1;
  const depth=c.depth??(type?.62:im?1:.32);
  for(const shot of plan.rigs71||[]){
   carry.set(shot.in,{dx,zoom});
   if(c.resetCamera||c.at>=shot.out||c.out<=shot.out)continue;
   if(shot.move==='slide')dx-=1080*shot.amount*depth;
   if(shot.move==='dolly')zoom*=1+shot.amount*depth;
  }
  const sample=artTrack(c.keys||[{f:c.at}],c.pose),ghost=[];
  if(type&&![c.travel81.enter,c.travel81.exit].some(x=>specials81.includes(x))&&c.trail!==false&&!(window.__mvTemporal71&&c.trail!==true))for(let j=0;j<4;j++){
   const m=n.cloneNode(true);m.classList.add('echo');m.dataset.sfx='ignore';m.removeAttribute('data-sfx-id');m.setAttribute('aria-hidden','true');wrap.insertBefore(m,n);ghost.push(m)
  }
  nodes.push({c,wrap,mask,gate,n,sample,ghost,carry});
 }
 await Promise.all(ready);await document.fonts.ready;
 for(const bake of bakes97) await bake();
 for(const {n,c,wrap} of sizing){
  const cap=c.maxWidth8??910;
  if(!(cap>0&&cap<=1080))throw Error('Check maxWidth8 on '+c.id);

  // offsetWidth is in composition pixels even in a scaled preview.
  if(n.offsetWidth>cap){
   const size=Math.floor(c.size*cap/n.offsetWidth);
   for(const v of wrap.querySelectorAll('.type'))v.style.fontSize=size+'px';
  }
 }
 
 const end=plan.frames??Math.max(...plan.layers.map(c=>c.out));
 for(const v of nodes){
  v.travel=route81(v.c,v.n,end);
  if(v.c.space95) Object.assign(v.travel.info,{first:v.c.at,last:v.c.out-.000001,enter:'camera',exit:'camera',spatial95:true});
  v.side=(v.c.key8??light8.key??[.26])[0]>.5?-1:1;
  v.cast=cast81(v.c,v.n,v.wrap,v.side);
 }
 await Promise.all([...scene.querySelectorAll('.projection81 img')].map(im=>im.decode()));
 scene.__travel81=nodes.map(v=>v.travel.info);
 const sweeps97=[];
 for(const s of plan.world95||[]){
  for(let j=1;j<s.keys.length;j++){
   const a=s.keys[j-1],b=s.keys[j],rate=Math.hypot(b.aim[0]-a.aim[0],b.aim[1]-a.aim[1])/(b.f-a.f);
   if(rate>42)sweeps97.push([a.f,b.f,Math.min(6,rate*.055)]);
  }
 }
 function draw(f,camera=null,rig=null){
  const leg=sweeps97.find(([a,b])=>f>a&&f<b);
  const softness=leg?leg[2]*Math.sin(Math.PI*(f-leg[0])/(leg[1]-leg[0]))**2:0;
  scene.style.filter=softness>.35?'blur('+softness.toFixed(2)+'px)':'none';
  roomClock(f);if(world)world.seek(f);
  const z=focus(f).z,flow=flow71(f,cuts);
  for(const {c,wrap,mask,gate,n,sample,ghost,carry,travel,side,cast} of nodes){
   if(mask){
    const g=gate,t=Math.max(0,Math.min(1,(f-g.start)/(g.end-g.start))),q=t*t*(3-2*t);
    const v=g.mode==='in'?q:1-q,[x,y]=g.center,[ex,ey]=g.finish??g.center;
    const radius=Math.hypot(Math.max(x,1080-x,ex,1080-ex),Math.max(y,1920-y,ey,1920-ey))+4;
    mask.style.clipPath=v===1?'none':'circle('+(radius*v)+'px at '+(x+(ex-x)*q)+'px '+(y+(ey-y)*q)+'px)';
    mask.style.visibility=v===0?'hidden':'visible';
   }
   if(f<travel.info.first||f>travel.info.last){wrap.style.display='none';continue}
   wrap.style.display='block';let a=sample(f);
   if(!c.space95&&camera&&rig&&c.kind!=='host'&&c.camera!==false&&!c.style?.includes('folio')){
    const d=c.depth??(c.kind==='type'?.62:c.kind==='image'?1:.32),u=rig.amount*camera.progress*d;
    const saved=carry.get(rig.in);
    if(saved)a={...a,x:a.x+saved.dx,scale:a.scale*saved.zoom};
    if(rig.move==='slide')a={...a,x:a.x-1080*u};
    if(rig.move==='dolly')a={...a,scale:a.scale*(1+u)};
   }
   // A lens lock is compatible with slow stage action. Keep documentary evidence fixed.
   if(!c.space95&&!c.style?.includes('folio')&&c.kind!=='rule'&&(c.camera!==false||c.kind==='image')){
    const gain=c.flowGain??(c.kind==='image'?1:c.kind==='type'?.44:c.kind==='host'?0:.58);
    const glide=c.kind==='image'?Math.max(.38,gain):gain;
    a={...a,x:a.x+flow.x*glide,y:a.y+flow.y*glide,scale:a.scale*(1+(flow.zoom-1)*glide)};
   }
   if(['image','rect','ring','host'].includes(c.kind)&&!c.proof8&&!c.style?.includes('folio')){
    const factor=c.scale92??1.045;
    a={...a,x:540+(a.x-540)*factor,y:908+(a.y-908)*factor,scale:a.scale*factor};
   }
   if(c.space95){world.project(wrap,c.space95);a={...a,opacity:travel.info.opacity};}
   else a=travel.apply(wrap,a,f);
   // World anchors are present before their spoken cue. Keep unrevealed words offstage.
   if(c.kind==='type'&&c.space95&&!c.silent&&!c.shadowOnly81&&c.reveal97!==false){
    const beat=c.reveal97??c.hits9?.[0]?.f;
    if(Number.isFinite(beat)){
      const u=sat((f-beat+5)/5),e=1-(1-u)**3;
      n.dataset.reveal97=String(u*u*(3-2*u));a.opacity*=u*u*(3-2*u);a.y+=32*(1-e);a.scale*=.93+.07*e;
    }
   }
   // Local accent reaches its maximum exactly on the spoken word. Absolute time, seek-safe.
   delete n.dataset.hit9;
   for(const h of c.hits9||[]){
    const t=f-h.f, u=1-Math.abs(t)/(t<0?4:8);
    if(u<=0)continue;
    const w=u*u*(3-2*u);
    if(h.fx==='turn')a.ry+=6*w;
    if(h.fx==='slide')a.x+=19*w;
    if(h.fx==='lift')a.y-=15*w;
    if(h.fx==='focus'){a.blur*=1-w;a.scale*=1+.026*w}
    if(h.fx==='punch')a.scale*=1+.048*w;
    if(Math.abs(t)<.001)n.dataset.hit9=String(h.f);
   }
   if(c.cross)(mask||wrap).style.zIndex=String(a.z<c.cross.z?c.cross.behind:c.cross.front);
   if(c.kind==='rect')n.style.borderRadius=a.radius+'%';
   const now=sample(f),prev=sample(Math.max(c.at,f-.25)),next=sample(Math.min(c.out,f+.25));
   const velocity=Math.hypot(next.x-prev.x,next.y-prev.y,.38*(next.z-prev.z),230*(next.scale-prev.scale));
   paint(n,a,z,c,a.opacity,velocity);
   accent81(n,c,wrap,a,f,side);
   if(plan.rooms96)shade96(n,c,side,f);
   if(cast)cast(f,a);
   if(c.kind==='image'||c.kind==='type')n.dataset.window81=String(a.effect81?1-a.accent81:1);
   if(ghost.length){
    const speed=velocity;
    const k=a.clear81?0:sat((speed-2)/32);
    for(let i=0;i<ghost.length;i++){
     const m=ghost[i];m.style.display=k>.02?'block':'none';
     if(k>.02){const h=sample(Math.max(c.at,f-(i+1)*.155));paint(m,{...h,x:h.x+a.x-now.x,y:h.y+a.y-now.y,scale:now.scale?h.scale*a.scale/now.scale:h.scale,blur:h.blur+2.3},z,c,k*a.opacity*(.185-.03*i))}
    }
   }
  }
 }
 draw.world95=world;draw.scene=scene;draw.host=id=>nodes.find(x=>x.c.id===id)?.n;
 draw(0);return draw;
}
// Morph compatible THREE.BufferGeometry pairs. Same vertex correspondence is required.
export function meshMorph7(mesh,goal,from,to){
 const a=mesh.geometry,b=goal.geometry,p=a.getAttribute('position'),q=b.getAttribute('position');
 if(p.count!==q.count||p.itemSize!==q.itemSize||!(to>from)||Boolean(a.index)!==Boolean(b.index)||
 (a.index&&(a.index.count!==b.index.count||a.index.array.some((v,i)=>v!==b.index.array[i]))))throw Error('Incompatible topology. Use a matched cut or a motivated wipe.');
 mesh.geometry=a.clone();mesh.geometry.morphTargetsRelative=false;mesh.geometry.morphAttributes.position=[q.clone()];
 if(a.attributes.normal&&b.attributes.normal)mesh.geometry.morphAttributes.normal=[b.attributes.normal.clone()];
 mesh.updateMorphTargets();mesh.frustumCulled=false;
 return frame=>{mesh.morphTargetInfluences[0]=curve(sat((frame-from)/(to-from)),'smooth')};
}
