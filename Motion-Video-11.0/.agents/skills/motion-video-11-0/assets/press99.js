// Frame-addressable perspective plates. All units in the 1080x1920 stage.
window.init99=async function(plan){
 const canvas=document.querySelector('canvas'),c=canvas.getContext('2d',{alpha:false});
 const W=1080,H=1920,R='#d50914',K='#121114',P='#f8f6f3',photos={};
 for(const [name,url] of Object.entries(plan.images)){let im=new Image();im.src=url;await im.decode();photos[name]=im}
 for(const [name,url] of Object.entries(plan.fonts)){let face=new FontFace(name,'url('+url+')');document.fonts.add(await face.load())}
 const clamp=x=>Math.max(0,Math.min(1,x)),smooth=x=>clamp(x)**2*(3-2*clamp(x)),tau=Math.PI*2;
 function circle(x,y,r,col,stroke=0){c.beginPath();c.arc(x,y,r,0,tau);if(stroke){c.strokeStyle=col;c.lineWidth=stroke;c.stroke()}else{c.fillStyle=col;c.fill()}}
 function line(x,y,u,v,col,w=1){c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(x,y);c.lineTo(u,v);c.stroke()}
 function txt(s,x,y,size,font,col,max=960,align='center',sh=0){
  c.save();c.fillStyle=col;c.font=size+'px '+font+',viet';c.textAlign=align;c.textBaseline='middle';
  if(sh){c.shadowColor='rgba(0,0,0,.54)';c.shadowOffsetY=sh*.44;c.shadowBlur=sh}
  let width=c.measureText(s).width;if(width>max)c.font=(size*max/width)+'px '+font+',viet';
  c.fillText(s,x,y);c.restore()
 }
 let grain=document.createElement('canvas');grain.width=grain.height=190;let gc=grain.getContext('2d'),px=gc.createImageData(190,190),seed=117;
 for(let i=0;i<px.data.length;i+=4){seed=(Math.imul(seed,1664525)+1013904223)>>>0;px.data[i]=px.data[i+1]=px.data[i+2]=seed>>>24;px.data[i+3]=13}gc.putImageData(px,0,0);let paper=c.createPattern(grain,'repeat')
 function shot(i,f,transition){
  let a=plan.beats[i],b=plan.beats[i+1],t=(f-a.f)/((b?.f??plan.frames)-a.f),s=a.side,n=a.light=='night',ink=n?P:K,iv=n?K:P;
  let arc=a.move==='arc',pull=a.move==='pull',u=.24*(clamp(t)-.5)+.76*(smooth(t)-.5),anchor=a.anchor||[540+s*106,970],ax=anchor[0],ay=anchor[1];
  let depth=(pull?-1:1)*(a.travel11??(arc?.32:.55))*u+(transition>0?(b?.move==='pull'?-1:1):(pull?-1:1))*transition*.39,dx=arc?160*u:43*s*u,dy=arc?56*Math.sin(t*3.14):54*u;
  let recoil=0;
  for(const m of a.marks10||[]){
   const age=f-m.frame;
   if(m.kind==='punch')depth+=.128*smooth((age+9)/9)*(1-smooth(age/15));
   if(m.kind==='recoil')recoil=.18*smooth(age/5)*(1-smooth((age-5)/13));
  }
  depth= .52*Math.tanh(depth/.52);
  function plane(z,fn){
   c.save();let k=(1-z)/(1-z-depth*(z===-.16||z===.12?.33:1));
   c.translate(ax,ay);c.scale(k,k);c.rotate((arc?.044:-.014*s)*u+s*.036*transition);c.translate(-ax-dx/(1-z),-ay-dy/(1-z));fn();c.restore()
  }
  let g=c.createRadialGradient(ax,ay-115,64,ax,ay-115,1200);
  g.addColorStop(0,n?'#37383b':'#fffefa');g.addColorStop(.48,n?'#141418':'#e3e0de');g.addColorStop(1,n?'#040405':'#aaa4a3');
  c.fillStyle=g;c.fillRect(-1650,-2800,4380,7520);c.fillStyle=paper;c.fillRect(-1650,-2800,4380,7520);
  if(a.light==="night"){
   c.fillStyle="#fff";for(let j=1;j<=113;j++){c.globalAlpha=.16+(j%5)*.08;c.fillRect((j*743%1200)-60+15*u,(j*233%2020)-50-35*u,1+j%3,1+j%3)}c.globalAlpha=1
  }
  plane(-1.4,()=>{
   c.globalAlpha=.63;line(70,168,1010,168,ink,1.7);line(s>0?70:1010,168,s>0?70:1010,1670,ink);
   circle(540,920,760,ink,1.3);circle(540,-250,603,ink,1);
   txt(plan.series||'OBJECTS IN MOTION',82,130,24,'label',ink,550,'left');txt(('0'+(i+1)).slice(-2)+'   /   '+String(plan.beats.length).padStart(2,'0'),990,130,27,'label',ink,160,'right')
   txt(a.tag||'FIG. 0'+(i+1),s>0?90:990,1285,24,'label',ink,245,s>0?'left':'right')
   c.save();c.translate(102,1590);c.rotate(-Math.PI/2);txt(plan.label||'STUDY IN MOTION',0,0,19,'label',ink,435,'left');c.restore()
   for(let j=0;j<32;j++){let x=705+j*8;line(x,1665,x,1665-(j%4?20:43),ink,1+j%4)}
  });
  plane(-.56,()=>{
   let cx=540+s*155,cy=ay-20;
   let grad=c.createLinearGradient(220,580,680,1370);grad.addColorStop(0,n?'#f42521':'#ec1415');grad.addColorStop(1,'#93020b');
   if((a.layout||['orbit','frame','dial'][i%3])==='frame'){c.translate(cx,cy);c.rotate(-.11+s*.041*u);c.fillStyle=grad;c.fillRect(-338,-472,676,944);c.strokeStyle=R;c.lineWidth=4;c.strokeRect(-381,-519,762,1038);c.rotate(.11-s*.041*u);c.translate(-cx,-cy)}
   else if(a.layout==='beam'){
    c.save();c.translate(540,920);c.rotate(-.41);c.fillStyle=grad;c.fillRect(-120,-1450,240,2900);c.restore()
   }else if(a.layout==='eclipse'){
    circle(cx,cy,456,grad,32);circle(cx,cy,522,grad,2)
   }else circle(cx,cy,(a.red||414),grad);
   c.setLineDash([4,14]);circle(540-s*43,cy,485,R,4);c.setLineDash([]);circle(540-s*382,cy+338,28,R)
  });
  let fg=a.overlay??(i%3===1),x=540-s*(fg?20:40),y=a.ty??(fg?895:384);
  function heading(){
   plane(fg?.12:-.16,()=>{
    let p=smooth((f-a.f+6)/14);c.translate(x,y+105*(1-p));c.rotate((fg?-.042:.012)*s);
    let col=fg?P:ink;let e=smooth((f-a.f+3)/13);c.scale(.85+.11*e,.85+.11*e);
    if(fg){let halo=c.createRadialGradient(0,-46,10,0,-46,480);halo.addColorStop(0,'#0009');halo.addColorStop(1,'#0000');c.fillStyle=halo;c.fillRect(-500,-550,1000,1000)}
    c.translate(0,-8*u);
    txt(a.kicker,0,-146,70,'serif',col,780,'center',fg?13:4);
    txt(a.title,0,0,a.fontSize||178,'pop',col,fg?850:790,'center',fg?25:14)
    if(a.tail&&f>=a.tailAt){let k=smooth((f-a.tailAt)/6);txt(a.tail,54,158-33*k,83,'serif',col,750,'center',17)}
   })
  }
  if(!fg)heading();
  plane(0,()=>{
   let im=photos[a.subject],w=a.size,h=w*im.height/im.width;
   if(h>1250){w*=1250/h;h=1250}
   let yy=ay+(a.offset??(fg?22:103)),xx=ax;
   c.translate(xx,yy);
   if(a.track){let pulse=clamp((f-a.f)/Math.max(1,(b?.f??plan.frames)-a.f));c.translate(0,(.5-pulse)*a.track)}
   if(a.layout==='dial'){
    for(let m=0;m<60;m++){c.save();c.rotate(tau*m/60+t*.095);line(0,-w*.53,0,-w*.53-(m%5?11:34),ink,m%5?2:5);c.restore()}
   }
   if(a.rock11){c.rotate(a.rock11*Math.sin(t*6.283)*Math.exp(-t*1.3))}
   if(a.spin){c.rotate(t*.15)}
   if(a.window){c.beginPath();c.arc(0,0,Math.min(w,h)*.481,0,tau);c.clip()}c.rotate((a.tilt??-.065*s)+.06*u*s);
   if(a.floor){c.save();c.translate(0,h*.49);c.scale(1,.085);let sh=c.createRadialGradient(0,0,0,0,0,w*.48);sh.addColorStop(0,'#000a');sh.addColorStop(1,'#0000');circle(0,0,w*.48,sh);c.restore()}
   c.shadowColor='#06030582';c.shadowBlur=a.soft||32;c.shadowOffsetX=(a.cast??-31)+u*11;c.shadowOffsetY=a.height||42;
   c.drawImage(im,-w/2,-h/2,w,h);
   c.shadowBlur=6;c.shadowColor='#0009';c.shadowOffsetX=2;c.shadowOffsetY=5;c.drawImage(im,-w/2,-h/2,w,h);
   for(const m of a.marks10||[]){
    if(m.kind!=='detail')continue;
    const age=f-m.frame;
    if(age< -6||age>24)continue;
    c.save();c.shadowColor='transparent';
    c.globalAlpha=smooth((age+6)/6)*(1-smooth((age-10)/14));
    const x=(m.point[0]-.5)*w,y=(m.point[1]-.5)*h,r=w*(.062+.055*(1-smooth((age+6)/6))+.01*smooth(age/22));
    circle(x,y,r,'#fff',7);circle(x,y,r,R,4);c.restore()
   }
   if(a.hand){
    let d=clamp((f-a.f)/a.hand),angle=-1.56+tau*d*.36;
    c.save();c.translate(w*((a.pivot?.[0]??.5)-.5),h*((a.pivot?.[1]??.5)-.5));c.rotate(angle);line(-w*.04,0,w*(a.arm??.29),0,R,7);circle(0,0,18,R);circle(0,0,7,K);c.restore()
   }
   if(a.globe){
    c.save();c.beginPath();c.arc(0,0,Math.min(w,h)/2-2,0,tau);c.clip();c.shadowColor='transparent';
    let light=c.createRadialGradient(-w*.2,-h*.22,0,-w*.18,-h*.2,w*.74);
    light.addColorStop(0,'#fff2');light.addColorStop(.36,'#10101500');light.addColorStop(.87,'#050406a9');light.addColorStop(1,'#040308ef');c.fillStyle=light;c.fillRect(-w/2,-h/2,w,h);c.restore()
   }
  });
  if(a.secondary){
   const v=a.secondary;
   plane(v.z,()=>{let pic=photos[v.id],w=v.w,h=w*pic.height/pic.width;c.save();c.translate(v.x,v.y);c.rotate(v.tilt||0);c.shadowColor='#0007';c.shadowBlur=21;c.shadowOffsetY=16;c.drawImage(pic,-w/2,-h/2,w,h);c.restore()})
  }
  if(a.signal){
   plane(.065,()=>{let x0=a.signal[0],y0=a.signal[1],x1=a.signal[2],y1=a.signal[3],p=clamp((f-a.f+3)/(a.flight||30));
    line(x0,y0,x1,y1,n?'#ffffff75':'#11000080',2);
    p-=recoil;let x=x0+(x1-x0)*p,y=y0+(y1-y0)*p;
    c.shadowColor=R;c.shadowBlur=19;line(x,y,x-.14*(x1-x0),y-.14*(y1-y0),R,7);circle(x,y,15,R);circle(x,y,7,P);
    if(p>=1)circle(x,y,24+22*Math.sin(t*2),R,3);
   })
  }
  if(fg)heading();
  plane(.23,()=>{
   let xx=s>0?127:951,yy=658;circle(xx,yy,36,ink,1.7);line(xx-53,yy,xx+53,yy,ink,2);line(xx,yy-53,xx,yy+53,ink,2);
   if(i%2===0){c.globalAlpha=n?.19:.17;c.filter='blur(7px)';txt(a.echo||a.title,540-260*u,1856,380,'pop',ink,1710)}
   else {c.globalAlpha=.7;line(109,1717,971,1717,ink,2);circle(965,1717,10,R)}
  });
 }
 function caption(f){
  const q=plan.captions.find(t=>f>=t.at&&f<t.end);if(!q)return;
  let str=q.words.filter(w=>w[0]<=f).map(w=>w[1]).join(' ');
  c.save();c.translate(540,1412);c.transform(1,0,-.17,1,0,0);c.font='bold 60px sub';c.fillStyle='#fff';c.textAlign='center';
  // Layered soft shadows, no outline.
  for(const [blur,dy,opacity] of [[27,6,.68],[15,4,.88],[8,3,.78]]){
   c.shadowColor='rgba(0,0,0,'+opacity+')';c.shadowBlur=blur;c.shadowOffsetY=dy;c.fillText(str,0,0,898)
  }
  c.restore()
 }
 window.frame99=f=>{
  let i=plan.beats.findLastIndex(a=>a.f<=f),j=plan.beats.findIndex((a,k)=>k>0&&Math.abs(f-a.f)<12);
  if(j<0)shot(i,f,0);
  else{
   let a=plan.beats[j],v=smooth((f-a.f+12)/24),pull=a.move==='pull',x=a.gate?.[0]??540,y=a.gate?.[1]??960;
   let radius=Math.hypot(Math.max(x,W-x),Math.max(y,H-y));
   let old=()=>shot(j-1,f,v),next=()=>shot(j,f,v-1);
   if(a.join==='match'){
    // Keep both shots moving around the same feature. Hide the cut behind the travelling edge.
    const phase=smooth((f-a.f+10)/20);
    const draw=(incoming)=>{
     const k=Math.exp((incoming?(pull?.74:-.24)*(1-v):(pull?-.24:.74)*v)*.82);
     c.save();c.translate(x,y);c.scale(k,k);c.translate(-x,-y);
     (incoming?next:old)();c.restore()
    };
    if(phase>0&&phase<1){
     draw(pull);
     c.save();c.beginPath();c.arc(x,y,radius*(pull?1-phase:phase),0,tau);c.clip();draw(!pull);c.restore()
    }else draw(phase===1);
   }else{
   (pull?next:old)();c.save();c.beginPath();
   if(a.join==='sweep'){c.translate(540,960);c.rotate(-.21);c.rect(-1000,-1400,2000*(pull?1-v:v),2800);c.rotate(.21);c.translate(-540,-960)}
   else c.arc(x,y,radius*(pull?1-v:v),0,tau);
   c.clip();(pull?old:next)();c.restore()}
  }
  if(j>0){
   const blur=1-Math.abs(f-plan.beats[j].f)/12;
   if(blur>.26){c.save();c.globalAlpha=.68*blur;c.filter='blur('+(blur*4.2)+'px)';c.drawImage(canvas,-2,-4,1084,1928);c.restore()}
  }
  caption(f);return canvas.toDataURL('image/jpeg',.976).split(',')[1]
 }
}