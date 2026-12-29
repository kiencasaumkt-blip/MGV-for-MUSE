// Optional Three.js example. Replace the lens orbits with subject-specific geometry for production.
import * as T from 'three';
import {meshMorph7} from './motion7.mjs';
export async function build(layer,art,plan){
 const {host,from,to}=art.morph,root=layer.host(host);
 if(!root)throw Error('Add a host to paper7.json for the morph.');
 const renderer=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});
 renderer.setSize(root.clientWidth,root.clientHeight,false);renderer.setClearColor(0,0);
 root.append(renderer.domElement);
 const scene=new T.Scene(),cam=new T.PerspectiveCamera(38,root.clientWidth/root.clientHeight,.05,80);
 const material=new T.MeshStandardMaterial({color:0x393939,metalness:.34,roughness:.36});
 const geometry=new T.TorusGeometry(.71,.157,48,120);
 const obj=new T.Mesh(geometry,material),target=new T.Mesh(geometry.clone(),material);
 const pos=target.geometry.attributes.position;
 for(let i=0;i<pos.count;i++){
  const x=pos.getX(i),y=pos.getY(i),a=Math.atan2(y,x);
  const rad=.74/Math.pow(Math.pow(Math.abs(Math.cos(a)),5)+Math.pow(Math.abs(Math.sin(a)),5),.2);
  const r=rad+Math.hypot(x,y)-.71;
  pos.setXYZ(i,r*Math.cos(a),r*Math.sin(a),pos.getZ(i)+.07*Math.sin(4*a));
 }
 target.geometry.computeVertexNormals();
 const morph=meshMorph7(obj,target,from,to);
 const key=new T.DirectionalLight(0xffffff,4),rim=new T.DirectionalLight(0xffffff,2.5);
 key.position.set(-3,5,4);rim.position.set(3,1,-2);
 scene.add(obj,key,rim,new T.HemisphereLight(0xffffff,0x888888,1));
 return (frame,p)=>{
  cam.position.fromArray(p.eye);cam.lookAt(...p.look);cam.fov=p.fov;cam.updateProjectionMatrix();
  morph(frame);const t=obj.morphTargetInfluences[0];obj.rotation.set(.18+.16*t,-.32+.52*t,.11-.35*t);
  renderer.render(scene,cam);
 };
}
