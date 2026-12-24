// Copy this example to the film project root. Use real meshes loaded by your scene module.
import * as THREE from 'three';
import {studio8} from './studio8.mjs';
export function lightSubject(renderer,scene,product,ground){
 product.updateWorldMatrix(true,true);
 const bounds=new THREE.Box3().setFromObject(product);
 if(bounds.isEmpty())throw Error('Load geometry before lighting');
 const ball=bounds.getBoundingSphere(new THREE.Sphere());
 const rig=studio8(renderer,scene,{center:ball.center.toArray(),radius:ball.radius,side:-1,shadow:true,staticMesh:false});
 product.traverse(o=>{if(o.isMesh){o.castShadow=true;o.receiveShadow=true}});
 if(ground)ground.receiveShadow=true;
 renderer.toneMapping=THREE.ACESFilmicToneMapping;
 renderer.toneMappingExposure=1;
 renderer.outputColorSpace=THREE.SRGBColorSpace;
 return rig;
}
