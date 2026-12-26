// Three.js r188. For real geometry only. Static IBL, one soft shadow map, no ray tracing.
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
export function studio8(renderer,scene,{radius=1,center=[0,0,0],side=-1,shadow=true,staticMesh=false,env=.23}={}){
 if(!(radius>0)||![1,-1].includes(side))throw Error('studio8 expects radius>0 and side -1 or 1');
 const prev={env:scene.environment,strength:scene.environmentIntensity,enabled:renderer.shadowMap.enabled,type:renderer.shadowMap.type};
 const rig=new THREE.Group(),origin=new THREE.Vector3(...center);
 const key=new THREE.DirectionalLight(0xfff8f0,3.15),rim=new THREE.DirectionalLight(0xe4efff,1.78);
 const fill=new THREE.HemisphereLight(0xf4f6ff,0xab9791,.26);
 key.position.set(side*2.4,3.1,2.2).multiplyScalar(radius).add(origin);
 rim.position.set(-side*2.8,1.55,-2.4).multiplyScalar(radius).add(origin);
 key.target.position.copy(origin);rim.target.position.copy(origin);
 rig.add(key,key.target,rim,rim.target,fill);scene.add(rig);
 if(shadow){
  renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFShadowMap;key.castShadow=true;
  const c=key.shadow.camera,e=radius*1.48;Object.assign(c,{left:-e,right:e,top:e,bottom:-e,near:.2*radius,far:8*radius});c.updateProjectionMatrix();
  key.shadow.mapSize.set(1024,1024);key.shadow.normalBias=.008*radius;key.shadow.bias=-.00015;
  key.shadow.radius=2.6;key.shadow.autoUpdate=!staticMesh;key.shadow.needsUpdate=true;
 }
 const room=new RoomEnvironment(),pmrem=new THREE.PMREMGenerator(renderer);
 const map=pmrem.fromScene(room,.04,.1,100,{size:128});
 scene.environment=map.texture;scene.environmentIntensity=env;
 room.dispose();pmrem.dispose();
 return {key,rim,fill,refresh(){key.shadow.needsUpdate=true},
  dispose(){scene.remove(rig);scene.environment=prev.env;scene.environmentIntensity=prev.strength;
   renderer.shadowMap.enabled=prev.enabled;renderer.shadowMap.type=prev.type;key.shadow.dispose();map.dispose();}};
}
