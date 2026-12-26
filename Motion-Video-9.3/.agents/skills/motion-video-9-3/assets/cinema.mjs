// Local Three r188. Coordinates in metres, only the hero is normalized to fit.
import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {BokehPass} from 'three/addons/postprocessing/BokehPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';

export const ease=u=>{u=T.MathUtils.clamp(u,0,1);return u*u*u*(10+u*(6*u-15))};
const vec=v=>new T.Vector3(...v);
export function studio(canvas,{paper=0xebe6de,exposure=1.03,dof=true}={}){
 const renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:false,preserveDrawingBuffer:true});
 renderer.setPixelRatio(1);renderer.setSize(1080,1920,false);
 renderer.toneMapping=T.ACESFilmicToneMapping;renderer.toneMappingExposure=exposure;
 renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap;
 const scene=new T.Scene(),cam=new T.PerspectiveCamera(37,9/16,.04,80);
 scene.background=new T.Color(paper);
 const gen=new T.PMREMGenerator(renderer),room=new RoomEnvironment();
 const env=gen.fromScene(room,.045);scene.environment=env.texture;scene.environmentIntensity=.55;
 room.dispose();gen.dispose();
 const key=new T.DirectionalLight(0xffecd6,2.45);
 key.position.set(-3.4,4,3.5);key.castShadow=true;
 Object.assign(key.shadow.camera,{left:-2.8,right:2.8,bottom:-2.8,top:2.8,near:.1,far:15});
 key.shadow.mapSize.set(2048,2048);key.shadow.normalBias=.006;key.shadow.bias=-.00015;
 const rim=new T.DirectionalLight(0xc9dcff,2.1);rim.position.set(3.2,2,-3.8);
 scene.add(key,rim,new T.HemisphereLight(0xfff6f0,0x524a48,.50));
 const floor=new T.Mesh(new T.PlaneGeometry(40,40),new T.ShadowMaterial({opacity:.35}));
 floor.rotation.x=-Math.PI/2; floor.position.y=-.9;floor.receiveShadow=true;scene.add(floor);
 const composer=dof?new EffectComposer(renderer):null;
 let lens;
 if(dof){
  composer.addPass(new RenderPass(scene,cam));
  lens=new BokehPass(scene,cam,{focus:5,aperture:.0015,maxblur:.006});
  composer.addPass(lens);composer.addPass(new OutputPass());
 }
 async function hero(url,span=1.85){
  const gltf=await new GLTFLoader().loadAsync(url);
  const pivot=new T.Group(),m=gltf.scene;
  m.updateMatrixWorld(true);
  const bounds=new T.Box3().setFromObject(m),size=bounds.getSize(new T.Vector3());
  if(bounds.isEmpty())throw Error('Empty model');
  const k=span/Math.max(size.x,size.y,size.z);
  m.position.sub(bounds.getCenter(new T.Vector3()));
  m.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true;}});
  pivot.add(m);pivot.scale.setScalar(k);scene.add(pivot);
  floor.position.y=-size.y*k*.5-.003;
  return {pivot,model:m,animations:gltf.animations};
 }
 // Single-view cutouts stay nearly frontal. Use geometry for a broad arc.
 async function photo(url,xyz,height,{mono=false,order=0}={}){
  const tex=await new T.TextureLoader().loadAsync(url);
  tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4;
  const mat=new T.MeshBasicMaterial({map:tex,transparent:true,alphaTest:.045,depthWrite:false,toneMapped:false});
  if(mono)mat.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <map_fragment>','#include <map_fragment>\ndiffuseColor.rgb=vec3(dot(diffuseColor.rgb,vec3(.2126,.7152,.0722)));')};
  const plane=new T.Mesh(new T.PlaneGeometry(height*tex.image.width/tex.image.height,height),mat);
  plane.position.copy(vec(xyz));plane.renderOrder=order;scene.add(plane);return plane;
 }
 function shoot(u,a,b,{arc=[0,0,0],focusA,focusB,aperture=.0015,linear=false}={}){
  const t=linear?T.MathUtils.clamp(u,0,1):ease(u);
  const target=vec(a.look).lerp(vec(b.look),t);
  cam.position.copy(vec(a.eye).lerp(vec(b.eye),t).addScaledVector(vec(arc),4*t*(1-t)));
  cam.fov=T.MathUtils.lerp(a.fov??37,b.fov??37,t);cam.lookAt(target);
  cam.updateProjectionMatrix();cam.updateMatrixWorld();
  if(composer){
   const focal=focusA?vec(focusA).lerp(vec(focusB??focusA),t):target;
   lens.uniforms.focus.value=Math.max(.1,-focal.applyMatrix4(cam.matrixWorldInverse).z);
   lens.uniforms.aperture.value=aperture;composer.render(0);
  }else renderer.render(scene,cam);
 }
 return {scene,cam,renderer,hero,photo,shoot,floor,key,rim,composer};
}
