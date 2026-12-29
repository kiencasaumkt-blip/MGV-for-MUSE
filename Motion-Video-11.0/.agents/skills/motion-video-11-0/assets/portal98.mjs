// Optional for actual 3D meshes only. One shared offscreen target, no CPU readback.
import {WebGLRenderTarget} from 'three';
export function portal98(renderer,width=540,height=960){
 if(![width,height].every(Number.isInteger)||width<1||height<1||width*height>1080*1920)throw Error('Portal resolution');
 const rt=new WebGLRenderTarget(width,height,{samples:0,depthBuffer:true,stencilBuffer:false,generateMipmaps:false});
 let closed=false;
 return {texture:rt.texture,draw(scene,camera){
  if(closed)throw Error('Disposed portal');
  const old=renderer.getRenderTarget(),face=renderer.getActiveCubeFace(),level=renderer.getActiveMipmapLevel();
  if(old===rt)throw Error('Portal feedback');
  try{renderer.setRenderTarget(rt);renderer.clear();renderer.render(scene,camera)}
  finally{renderer.setRenderTarget(old,face,level)}
 },dispose(){if(!closed){rt.dispose();closed=true}}};
}
