// ES module. Values in 1080x1920 composition pixels. No animation clock.
const sat = x => Math.max(0, Math.min(1, x));
const smooth = x => (x=sat(x),x*x*(3-2*x));
export async function loadV2Fonts(){
  const probe='Dựng phim hay hơn? HIỆU ỨNG đúng khoảnh khắc chuyển cảnh chính mình';
  for(const face of ['500 52px ManropeV2','italic 520 134px NewsV2','700 148px BarlowV2']){
    const loaded=await document.fonts.load(face,probe);
    if(!loaded.length) throw Error('Missing local face '+face);
  }
  await document.fonts.ready;
}
// Apply only to inner spans. Remove old parent opacity/translate reveal first.
export function typeAt(el, f, start, exit, {duration=7,tail=5,x=0,y=24,blur=10,zoom=.985}={}){
  const enter=1-(1-sat((f-start)/duration))**3;
  const out=smooth((f-exit)/tail);
  const k=1-enter;
  el.style.opacity=String(enter*(1-out));
  el.style.transform='translate3d('+(x*k)+'px,'+(y*k-12*out)+'px,0) scale('+(1+(zoom-1)*k)+')';
  const radius=blur*k+6*out;
  el.style.filter=radius<.05?'none':'blur('+radius+'px)';
}
// Symmetric samples, exposure 144 degrees. Pass inclusive integer bounds.
// Split at each true cut, including 157. Do not round these times before rendering.
export function shutter(f,lo,hi,n=6,degrees=144){
  return Array.from({length:n},(_,i)=>Math.max(lo,Math.min(hi+.9999,f+((i+.5)/n-.5)*degrees/360)));
}
// Provide the 4 real world-space corners of the chosen film cell after UV scrolling.
// Use the identical WebGL viewport. Call after lookAt and before overlay compositing.
export function projectCell(camera,points,w=1080,h=1920){
  camera.updateMatrixWorld(true);
  const ndc=points.map(p=>p.clone().project(camera));
  if(ndc.some(p=>!Number.isFinite(p.x+p.y+p.z)||Math.abs(p.z)>1))return '';
  return ndc.map(p=>[(p.x+1)*w/2,(1-p.y)*h/2].join(',')).join(' ');
}
// BokehPass uses axial view-space depth, not radial camera-to-object length.
export function focusDepth(camera,point){
  camera.updateMatrixWorld(true);
  return Math.max(camera.near,-point.clone().applyMatrix4(camera.matrixWorldInverse).z);
}
