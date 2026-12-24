// One intentional move per shot. World units are relative to the pivot in look.
export function pose5(plan,frame){
 const f=Math.max(0,Math.min(frame,plan.at(-1).out-1));
 const s=plan.find(x=>x.in<=f && f<x.out);
 if(!s)throw Error('Camera coverage at '+frame);
 const [pre,post]=s.hold, t=Math.max(0,Math.min(1,(f-s.in-pre)/Math.max(1,s.out-s.in-1-pre-post)));
 const q=t*t*(.8*(3-2*t)+.2*t*(10+t*(-15+6*t))), look=s.look.slice(), eye=s.eye.slice(), a=s.amount*q;
 const d=eye.map((x,i)=>x-look[i]),R=Math.hypot(...d),h=Math.hypot(d[0],d[2]);
 if(s.move==='dolly') for(let i=0;i<3;i++)eye[i]=look[i]+d[i]/(1+a);
 if(s.move==='slide'){
  const offset=[d[2]/h*a*R,0,-d[0]/h*a*R];
  for(let i=0;i<3;i++){eye[i]+=offset[i];look[i]+=offset[i]}
 }
 if(s.move==='arc'){
  const w=a*Math.PI/180;
  eye[0]=look[0]+d[0]*Math.cos(w)+d[2]*Math.sin(w);
  eye[2]=look[2]-d[0]*Math.sin(w)+d[2]*Math.cos(w);
 }
 const result={eye,look,fov:s.fov,world:s.world,progress:q,start:s.in,move:s.move};
 if(typeof window!=='undefined')window.__camera5={...result,frame:f};
 return result;
}
export function shoot5(rig,plan,frame,opt={}){
 const p=pose5(plan,frame);
 rig.shoot(0,p,p,{aperture:opt.aperture??.0009,focusA:opt.focus??p.look});
 if(typeof window!=='undefined') window.__camera5={...window.__camera5,eye:rig.cam.position.toArray(),fov:rig.cam.fov};
 return p;
}
// DOM plates: call on a clean wrapper; never resize captions or animate the whole viewport.
export function plate5(el,plan,frame,depth=1){
 const p=pose5(plan,frame),s=plan.find(x=>x.in===p.start);
 if(s.move==='arc')throw Error('Use real geometry for an arc');
 let x=s.move==='slide'?-s.amount*p.progress*depth*100:0;
 let k=s.move==='dolly'?1+s.amount*p.progress*depth:1;
 el.style.transformOrigin=(s.anchor?.[0]??50)+'% '+(s.anchor?.[1]??50)+'%';
 el.style.transform='translate3d('+x+'%,0,0) scale('+k+')';
 return p;
}
