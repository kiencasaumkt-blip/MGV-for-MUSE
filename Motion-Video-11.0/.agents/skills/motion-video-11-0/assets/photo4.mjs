// Responsive photo layers at 1080 x 1920. No network access, baked color or automatic skin recoloring.
const clamp=(x,min,max)=>Math.max(min,Math.min(max,x));
export const palettes={
  lagoon:{bg:'#102d3b',light:'#198f92',hot:'#ff6845',type:'#fff4da'},
  plum:{bg:'#291f47',light:'#77457d',hot:'#ff9871',type:'#fff5e6'},
  citrus:{bg:'#243d34',light:'#81945a',hot:'#ffb947',type:'#fff6df'}
};
async function load(path){
  const im=new Image();im.src=path;await im.decode();return im;
}
export async function photo4(root,{subject,background,palette='lagoon',crop=[.5,.5],anchor=[.5,1],height=1.06,subjectX=.56,subjectY=1.025,blur=9,grade=1.04}){
  const colors=palettes[palette]||palette;
  const [hero,bg]=await Promise.all([load(subject),background?load(background):null]);
  const frame=document.createElement('div');
  Object.assign(frame.style,{position:'absolute',inset:'0',overflow:'hidden',isolation:'isolate',pointerEvents:'none',background:'radial-gradient(ellipse at 74% 42%,'+colors.light+','+colors.bg+' 82%)'});
  root.append(frame);
  // Derive the non-transparent bounding box. Refuse a rectangular opaque snapshot.
  const temp=document.createElement('canvas');temp.width=288;temp.height=Math.max(1,Math.round(288*hero.naturalHeight/hero.naturalWidth));
  const ctx=temp.getContext('2d');ctx.drawImage(hero,0,0,temp.width,temp.height);
  const rgba=ctx.getImageData(0,0,temp.width,temp.height).data;
  let l=temp.width,t=temp.height,r=-1,b=-1,transparent=0;
  for(let i=3;i<rgba.length;i+=4){
    const p=(i-3)/4,x=p%temp.width,y=Math.floor(p/temp.width);
    if(rgba[i]<18)transparent++;
    if(rgba[i]<90)continue;
    l=Math.min(l,x);t=Math.min(t,y);r=Math.max(r,x);b=Math.max(b,y);
  }
  if(r<=l||b<=t||transparent<.025*temp.width*temp.height)throw Error('Need a real alpha cutout. Inspect '+subject);
  const width=root.clientWidth||1080,H=root.clientHeight||1920;
  if(bg){
    Object.assign(bg.style,{position:'absolute',inset:'-12%',width:'124%',height:'124%',objectFit:'cover',
      objectPosition:clamp(crop[0]*100,0,100)+'% '+clamp(crop[1]*100,0,100)+'%',opacity:'.77',
      filter:'blur('+blur+'px) saturate(1.04) brightness(.82)'});
    frame.append(bg);
  }
  const flare=document.createElement('div');
  Object.assign(flare.style,{position:'absolute',inset:'-10%',background:'radial-gradient(ellipse at 80% 58%,'+colors.hot+'88, transparent 43%),linear-gradient(148deg,'+colors.bg+'bb,transparent 59%)'});
  frame.append(flare);
  const scale=H*height/(b-t+1);
  const px=(l+anchor[0]*(r-l+1))*scale,py=(t+anchor[1]*(b-t+1))*scale;
  Object.assign(hero.style,{position:'absolute',maxWidth:'none',width:temp.width*scale+'px',height:temp.height*scale+'px',
    left:width*subjectX-px+'px',top:H*subjectY-py+'px',transformOrigin:px+'px '+py+'px',
    filter:'saturate('+grade+') drop-shadow(-12px 20px 30px #100e1944)'});
  frame.append(hero);
  const shade=document.createElement('div');
  Object.assign(shade.style,{position:'absolute',inset:'0',background:'linear-gradient(180deg,'+colors.bg+'88 0%, transparent 32%,transparent 65%,'+colors.bg+'90 100%)'});
  frame.append(shade);
  return {frame,hero,bg,colors,draw(u){
    const q=clamp(u,0,1),v=q*q*(3-2*q);
    if(bg)bg.style.transform='translate3d('+(-2.5+4.8*v)+'%,'+(-1+2*v)+'%,0) scale('+(1.06-.035*v)+')';
    flare.style.transform='translateX('+(3-7*v)+'%)';
    hero.style.transform='translate3d('+((.5-v)*.085*width)+'px,0,0) scale('+(1+.058*v)+')';
  }};
}
