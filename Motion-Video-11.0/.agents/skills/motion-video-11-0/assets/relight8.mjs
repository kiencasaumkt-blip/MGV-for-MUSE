// One shared WebGL2 pass at load. No fragment loop, video-sized framebuffer or readback on seek.
// Values are display-referred. This is photographic grading, not inferred geometry or path tracing.
const presets8={metal:[.41,.29,.17,.47],glass:[.43,.32,.155,.44],paper:[.31,.035,.07,.31],
 plastic:[.29,.115,.086,.29],portrait:[.235,.016,.057,.17],matte:[.31,.055,.095,.33],fabric:[.265,.026,.064,.245]};
const vert8=`#version 300 es
out vec2 uv;
void main(){vec2 v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(v*2.-1.,0.,1.);uv=vec2(v.x,1.-v.y);}`;
const frag8=`#version 300 es
precision highp float;
uniform sampler2D photo;
uniform vec4 style;
uniform vec2 stepUV;
uniform vec2 light;
uniform float gain;
uniform vec4 lens81;
uniform float aperture81, power81;

in vec2 uv;out vec4 rgba;
float luma(vec4 v){return dot(v.rgb/max(v.a,.00001),vec3(.2126,.7152,.0722));}
float safeY(vec4 v,float y){return mix(y,luma(v),smoothstep(.15,.98,v.a));}
void main(){
 vec4 c=textureLod(photo,uv,0.);
 // Local ellipse in image UV, not screen space. Premultiplied mip pyramid prevents black fringes.
 float dist=length((uv-lens81.xy)/lens81.zw);
 float coc=aperture81*smoothstep(.77,1.95,dist);
 vec4 soft=textureLod(photo,uv,log2(1.+coc*1.75));
 float blend=smoothstep(.0,1.3,coc);
 vec4 base=mix(c,soft,blend);
 if(base.a<.002){rgba=vec4(0);return;}
 vec2 dx=vec2(stepUV.x,0.),dy=vec2(0.,stepUV.y);
 float y=luma(base);
 float l=safeY(texture(photo,uv-dx),y),r=safeY(texture(photo,uv+dx),y);
 float t=safeY(texture(photo,uv-dy),y),b=safeY(texture(photo,uv+dy),y);
 float mean=(l+r+t+b)*.25,edge=abs(y-mean);
 float detail=(1.-blend)*clamp(y-mean,-.085,.085)*style.w*smoothstep(.004,.018,edge)*(1.-smoothstep(.18,.4,edge));
 vec2 d=uv-light;
 float key=exp(-dot(d*vec2(2.25,2.82),d*vec2(2.25,2.82)));
 float shade=clamp(.47+(light.x<.5?uv.x:1.-uv.x)*.38+uv.y*.28,0.,1.);
 float exposure=style.x*(1.56*key-.36*shade);
 float body=y+exposure*y*(1.-y)*1.68;
 body+=smoothstep(.07,.18,style.y)*.14*(y-.37)*4.*y*(1.-y);
 // Broad strip reflections affect only existing material highlights. Never add a lens flare to faces.
 float band=exp(-pow(abs((d.x+.34*d.y)*6.2),2.));
 float sheen=style.y*(.65*band+.35*key)*smoothstep(.17,.63,y)*(1.-y);
 float rim=style.z*(1.-texture(photo,uv+vec2((light.x<.5?-1.:1.)*(power81==0.?-3.:3.),-1.8)*stepUV).a)
   *smoothstep(.65,.98,c.a)*(.23+.77*(1.-uv.y))*(1.-y);
 // Local contrast with roll-off. Keep the shadow toe and specular detail.
 float metal=smoothstep(.08,.25,style.y);
 float k=power81*(.7+.3*metal);
 float shape=(1.2*key-.39*shade)*style.x*1.30;
 float value=body-y+k*(shape*y*(1.-y)+.19*(y-.46)*4.*y*(1.-y));
 float fill97=.24*y*(1.-y)*(1.-smoothstep(.08,.60,y));
 // Contrast from existing relief, limited to midtones. No invented depth on skin.
 vec2 slope=vec2(l-r,t-b);
 float relief=clamp(dot(slope,normalize(light-uv+vec2(.00001))),-.18,.18);
 float sculpt=(1.-blend)*metal*4.*y*(1.-y)*(.28*relief-.20*clamp(mean-y,0.,.09));
 float delta=fill97+gain*sculpt+gain*(value+detail+rim*(1.+.48*k)+sheen*(1.+.77*k));
 float headroom=max(.0001,delta>=0.?1.-y:y);
 float film=y+sign(delta)*headroom*(1.-exp(-abs(delta)/headroom));
 float result=power81==0.?clamp(y+delta,0.,1.):clamp(film,0.,1.);
 rgba=vec4(vec3(result),base.a);
}`;
let gpu8;
const cache8=new Map();
function init8(){
 const target=document.createElement('canvas');
 const gl=target.getContext('webgl2',{alpha:true,antialias:false,depth:false,premultipliedAlpha:false,preserveDrawingBuffer:true});
 if(!gl)return null;
 const program=gl.createProgram();
 for(const [type,source] of [[gl.VERTEX_SHADER,vert8],[gl.FRAGMENT_SHADER,frag8]]){
  const shader=gl.createShader(type);gl.shaderSource(shader,source);gl.compileShader(shader);
  if(!gl.getShaderParameter(shader,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(shader));
  gl.attachShader(program,shader);gl.deleteShader(shader);
 }
 gl.linkProgram(program);if(!gl.getProgramParameter(program,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(program));
 gl.useProgram(program);gl.disable(gl.DITHER);
 const tex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,tex);
 for(const key of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,key,gl.CLAMP_TO_EDGE);
 for(const key of [gl.TEXTURE_MIN_FILTER,gl.TEXTURE_MAG_FILTER])gl.texParameteri(gl.TEXTURE_2D,key,gl.LINEAR);
 return (pic,style,light,gain,lens,aperture,power)=>{
  const w=pic.naturalWidth,h=pic.naturalHeight,loc=k=>gl.getUniformLocation(program,k);
  if(Math.max(w,h)>gl.getParameter(gl.MAX_TEXTURE_SIZE))throw Error('Use a smaller web texture, keep original in source library.');
  target.width=w;target.height=h;gl.viewport(0,0,w,h);
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,pic);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.generateMipmap(gl.TEXTURE_2D);
  gl.uniform4fv(loc('lens81'),lens);gl.uniform1f(loc('aperture81'),aperture);gl.uniform1f(loc('power81'),power);
  const radius=Math.max(1,Math.min(3,w/910));
  gl.uniform2f(loc('stepUV'),radius/w,radius/h);gl.uniform2fv(loc('light'),light);
  gl.uniform4fv(loc('style'),style);gl.uniform1f(loc('gain'),gain);gl.drawArrays(gl.TRIANGLES,0,3);
  if(gl.isContextLost()||gl.getError()!==gl.NO_ERROR)throw Error('Lighting pass failed');
  // toBlob captures the current buffer before the next asset uses the same WebGL context.
  return new Promise((resolve,reject)=>target.toBlob(b=>b?resolve(URL.createObjectURL(b)):reject(Error('Texture bake failed')),'image/png'));
 };
}
export async function relight8(pic,c,global={}){
 await pic.decode();
 const source=pic.currentSrc,material=c.material8||'matte';
 if(c.proof8||material==='proof'||global.enabled===false||c.relight8===false){pic.dataset.pass8='original';return}
 if(!Object.hasOwn(presets8,material))throw Error('Unknown material8 '+material);
 const light=c.key8??global.key??[.26,.28],gain=c.lightGain8??global.gain??1;
 if(!Array.isArray(light)||light.length!==2||!light.every(v=>Number.isFinite(v)&&v>=0&&v<=1)||!Number.isFinite(gain)||gain<0||gain>1.35)throw Error('Check key8/lightGain8');
 if(gpu8===undefined)gpu8=init8();
 if(!gpu8){
  if(global.requireGPU)throw Error('WebGL2 unavailable. Inspect the GPU or enable the fallback.');
  pic.dataset.pass8='css-fallback';pic.style.filter='grayscale(1) contrast(1.12)';return;
 }
 const o=c.lens81??{},portrait=material==='portrait';
 const lens=[...(o.focus??(portrait?[.5,.38]:[.5,.47])),...(o.radius??(portrait?[.28,.21]:[.32,.27]))];
 const classic=global.compare80===true;
 const aperture=classic?0:(o.blur??(portrait?1.6:1.15))*Math.max(1,pic.naturalWidth/(c.w||1080));
 const power=classic?0:(c.power81??global.power81??(portrait?.72:.94));
 if(lens.length!==4||!lens.every((v,i)=>Number.isFinite(v)&&v>=(i<2?0:.04)&&v<=1)||!Number.isFinite(aperture)||aperture<0||!(Number.isFinite(o.blur??0)&&(o.blur??0)<=12)||!Number.isFinite(power)||power<0||power>1.6)throw Error('Check lens81 / power81 on '+c.id);
 pic.dataset.lens81=JSON.stringify({lens,aperture,power});
 const key=JSON.stringify([source,material,light,gain,lens,aperture,power]);
 if(!cache8.has(key))cache8.set(key,gpu8(pic,presets8[material],light,gain,lens,aperture,power));
 const url=await cache8.get(key);pic.src=url;await pic.decode();
 pic.dataset.pass8='shader-'+material;
 pic.__relight8={source,url};
}
