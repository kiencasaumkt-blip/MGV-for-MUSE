import {PerspectiveCamera,Vector3,CatmullRomCurve3,Matrix4} from 'three';
// Units: px at z=0. Y down in author coordinates. No accumulated time.
export function makeWorld95(spec,end){
 const lens=1650, camera=new PerspectiveCamera(360/Math.PI*Math.atan(960/lens),1080/1920,1,50000);
 const vec=v=>{if(!Array.isArray(v)||v.length!==3||!v.every(Number.isFinite))throw Error('world95 xyz');return new Vector3(v[0],-v[1],v[2])};
 let next=0;
 const segments=spec.map(s=>{
  if(s.in!==next||!(s.out>s.in)||!Number.isInteger(s.out))throw Error('world95 coverage');
  next=s.out;
  const k=s.keys;
  if(k.length<2||k[0].f!==s.in||k.at(-1).f!==s.out||k.some((p,i)=>!Number.isFinite(p.f)||i&&p.f<=k[i-1].f))throw Error('world95 timing');
  const path=name=>new CatmullRomCurve3(k.map(p=>vec(p[name])),false,'centripetal');
  const eye=path('eye'),aim=path('aim');
  for(let i=1;i<k.length;i++)if(eye.points[i].distanceTo(eye.points[i-1])<.01)throw Error('Static camera: add drift');
  return {...s,k,eye,aim};
 });
 if(next!==end)throw Error('world95 duration');
 const pos=new Vector3(),target=new Vector3(),view=new Matrix4(),m=new Matrix4(),flip=new Matrix4().makeScale(1,-1,1);
 function seek(f){
  const s=segments.find(v=>f>=v.in&&f<v.out);if(!s)throw Error('world95 frame '+f);
  const k=s.k,i=k.findIndex(v=>v.f>f)-1,a=k[i],b=k[i+1],dt=b.f-a.f,u=(f-a.f)/dt;
  // Hermite time remap, nonzero equal derivatives across both sides of each knot.
  const rate=j=>1/Math.max(j?k[j].f-k[j-1].f:0,j+1<k.length?k[j+1].f-k[j].f:0);
  const q=(i+u*u*(3-2*u)+dt*u*(1-u)*((1-u)*rate(i)-u*rate(i+1)))/(k.length-1);
  s.eye.getPoint(q,pos);s.aim.getPoint(q,target);
  // Incoming leg. A smooth envelope keeps the original endpoint velocity.
  const opt=b.move98||{}, pulse=Math.sin(Math.PI*u)**2;
  const arc=opt.arc??0,lift=opt.lift??0,push=opt.push??0;
  if(![arc,lift,push].every(Number.isFinite)||Math.abs(push)>.45)throw Error('move98 range '+f);
  pos.x+=arc*pulse; pos.y-=lift*pulse;
  pos.z-=(pos.z-target.z)*push*pulse;
  if(pos.z-target.z<20)throw Error('Invalid sightline '+f);
  camera.position.copy(pos);camera.lookAt(target);
  const ease=u*u*(3-2*u);
  const channel=(key,base)=>{const x=a[key]??base,y=b[key]??base;return x+(y-x)*ease};
  let zoom=channel('zoom95',1);
  const roll=channel('roll95',0);
  if(opt.lockSize){
   const da=vec(a.eye).distanceTo(vec(a.aim)),db=vec(b.eye).distanceTo(vec(b.aim));
   const za=a.zoom95??1,zb=b.zoom95??1;
   if(Math.abs(zb*da/(za*db)-1)>.01)throw Error('lockSize: match endpoint focal ratios '+f);
   zoom=pos.distanceTo(target)*((1-ease)*za/da+ease*zb/db);
  }
  if(!Number.isFinite(zoom)||zoom<.45||zoom>5||!Number.isFinite(roll)||Math.abs(roll)>20)throw Error('Lens range '+f);
  camera.rotateZ(roll*Math.PI/180);
  if(camera.zoom!==zoom){camera.zoom=zoom;camera.updateProjectionMatrix()}
  camera.updateMatrixWorld(true);
  view.copy(flip).multiply(camera.matrixWorldInverse).multiply(flip);
  return camera;
 }
 function project(wrap,xyz){
  const [x,y,z]=xyz;
  m.makeTranslation(x,y,z).premultiply(view);
  // CSS perspective expects screen at z=0 and the lens at z=1650.
  for(let j=0;j<16;j+=4){m.elements[j]*=camera.zoom;m.elements[j+1]*=camera.zoom}
  m.elements[14]+=lens;
  wrap.style.transformOrigin='540px 960px';
  wrap.style.transform='perspective('+lens+'px) matrix3d('+m.elements.join(',')+')';
  wrap.dataset.phase='read';
 }
 return {seek,project,camera};
}
