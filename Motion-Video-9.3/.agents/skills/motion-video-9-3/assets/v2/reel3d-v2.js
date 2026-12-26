// reel3d-v2.js — Studio-grade 3D 35mm film reel with RoomEnvironment PBR, machined rollers,
// backlit alphaTest celluloid strip, real EffectComposer + BokehPass rack focus, and seamless F252-266 push-through.
import * as THREE from "three";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
import { BokehPass } from "three/addons/postprocessing/BokehPass.js";
import { OutputPass } from "three/addons/postprocessing/OutputPass.js";
import { rangeProgress, easePower2In, easePower2Out, easePower2InOut, easePower3Out, lerp } from "./timing.js";
import { focusDepth, projectCell } from "./motion-v2.mjs";

const smoothstep = (t) => {
  t = Math.max(0, Math.min(1, t));
  return t * t * (3 - 2 * t);
};

export function createReel3DV2(canvas, storyImages) {
  const W = 1080;
  const H = 1920;

  const renderer = new THREE.WebGLRenderer({
    canvas,
    antialias: true,
    alpha: false,
    preserveDrawingBuffer: true,
    powerPreference: "high-performance",
  });
  renderer.setSize(W, H, false);
  renderer.setPixelRatio(1);
  renderer.setClearColor(0x0b0a0a, 1);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.12;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x0b0a0a);

  // PMREM Studio RoomEnvironment for crisp metallic reflections on brushed aluminum/steel
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envTex = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environment = envTex;
  scene.environmentIntensity = 0.85;

  // Macro cinema lens: 31 deg vertical FOV, 9:16 aspect
  const camera = new THREE.PerspectiveCamera(31, W / H, 0.1, 60);

  // Studio softbox lighting (world-fixed so highlights sweep across beveled metal rim as camera moves)
  const keyLight = new THREE.DirectionalLight(0xfff8ee, 2.2);
  keyLight.position.set(-4.2, 5.5, 6.2);
  scene.add(keyLight);

  const rimLight = new THREE.DirectionalLight(0xd4e6ff, 3.0);
  rimLight.position.set(5.8, 2.6, -4.5);
  scene.add(rimLight);

  // Backlight behind the 35mm strip for luminous celluloid glow
  const backGlow = new THREE.PointLight(0xfff5e8, 2.4, 14);
  backGlow.position.set(0.35, -0.35, -1.6);
  scene.add(backGlow);

  // Subtle crimson accent bounce near lower-left reel rim
  const redRim = new THREE.PointLight(0xc60019, 1.1, 9);
  redRim.position.set(-2.2, -1.2, 2.4);
  scene.add(redRim);

  // Procedural brushed metal textures (deterministic radial sheen, calibrated roughness ~0.26–0.36)
  function makeBrushedMaps() {
    const cR = document.createElement("canvas");
    cR.width = 512;
    cR.height = 512;
    const ctxR = cR.getContext("2d");
    ctxR.fillStyle = "#d8d8d8";
    ctxR.fillRect(0, 0, 512, 512);
    for (let r = 8; r < 256; r += 1.2) {
      const v = 195 + Math.round(Math.sin(r * 2.1) * 24 + Math.cos(r * 0.55) * 16);
      ctxR.strokeStyle = `rgb(${v},${v},${v})`;
      ctxR.lineWidth = 1.0;
      ctxR.beginPath();
      ctxR.arc(256, 256, r, 0, Math.PI * 2);
      ctxR.stroke();
    }
    const tex = new THREE.CanvasTexture(cR);
    tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
    return tex;
  }

  const brushedMap = makeBrushedMaps();
  const metalMat = new THREE.MeshStandardMaterial({
    color: 0xaeb4bd,
    metalness: 0.90,
    roughness: 0.34, // multiplied by brushedMap (~0.76-0.94) -> real 0.26-0.32
    roughnessMap: brushedMap,
    bumpMap: brushedMap,
    bumpScale: 0.012,
    envMapIntensity: 1.35,
  });

  const darkSteelMat = new THREE.MeshStandardMaterial({
    color: 0x2a2c30,
    metalness: 0.85,
    roughness: 0.38,
    envMapIntensity: 1.1,
  });

  // =========================================================================
  // 1. REEL ASSEMBLY (placed lower-left so only ~18% glowing rim enters frame!)
  // =========================================================================
  const reelGroup = new THREE.Group();
  reelGroup.position.set(-2.35, -1.85, -1.25);
  reelGroup.rotation.set(0.18, 0.52, -0.15);
  scene.add(reelGroup);

  const reelSpinGroup = new THREE.Group();
  reelGroup.add(reelSpinGroup);

  function makeFlangeGeom() {
    const outerR = 2.05;
    const shape = new THREE.Shape();
    shape.absarc(0, 0, outerR, 0, Math.PI * 2, false);
    const hubHole = new THREE.Path();
    hubHole.absarc(0, 0, 0.30, 0, Math.PI * 2, true);
    shape.holes.push(hubHole);
    for (let i = 0; i < 4; i++) {
      const a = (i * Math.PI) / 2 + Math.PI / 4;
      const hole = new THREE.Path();
      hole.absarc(Math.cos(a) * 1.18, Math.sin(a) * 1.18, 0.48, 0, Math.PI * 2, true);
      shape.holes.push(hole);
    }
    const g = new THREE.ExtrudeGeometry(shape, {
      depth: 0.045,
      bevelEnabled: true,
      bevelThickness: 0.024,
      bevelSize: 0.024,
      bevelSegments: 4,
      curveSegments: 64,
    });
    g.center();
    return g;
  }

  const flangeGeom = makeFlangeGeom();
  // Flange spacing z = +-0.58 (gap = 1.07 > strip width 0.84 -> ZERO intersection!)
  const frontFlange = new THREE.Mesh(flangeGeom, metalMat);
  frontFlange.position.z = 0.58;
  reelSpinGroup.add(frontFlange);

  const backFlange = new THREE.Mesh(flangeGeom, metalMat);
  backFlange.position.z = -0.58;
  reelSpinGroup.add(backFlange);

  // Specular machined outer bevel rings
  const rimGeom = new THREE.TorusGeometry(2.04, 0.038, 18, 84);
  const fRim = new THREE.Mesh(rimGeom, metalMat);
  fRim.position.z = 0.60;
  reelSpinGroup.add(fRim);
  const bRim = new THREE.Mesh(rimGeom, metalMat);
  bRim.position.z = -0.60;
  reelSpinGroup.add(bRim);

  // Hub + wound film core between flanges
  const rollGeom = new THREE.CylinderGeometry(1.52, 1.52, 0.88, 56);
  rollGeom.rotateX(Math.PI / 2);
  const rollMat = new THREE.MeshStandardMaterial({ color: 0x111114, metalness: 0.3, roughness: 0.45 });
  reelSpinGroup.add(new THREE.Mesh(rollGeom, rollMat));

  const hubGeom = new THREE.CylinderGeometry(0.45, 0.45, 1.24, 36);
  hubGeom.rotateX(Math.PI / 2);
  reelSpinGroup.add(new THREE.Mesh(hubGeom, darkSteelMat));

  // Two real machined guide rollers OUTSIDE reel outerR (r=2.05) guiding the strip cleanly toward camera!
  function addRoller(x, y, z) {
    const rg = new THREE.CylinderGeometry(0.14, 0.14, 1.12, 28);
    rg.rotateX(Math.PI / 2);
    const roller = new THREE.Mesh(rg, metalMat);
    roller.position.set(x, y, z);
    // End flanges on roller
    const capG = new THREE.CylinderGeometry(0.20, 0.20, 0.04, 28);
    capG.rotateX(Math.PI / 2);
    const c1 = new THREE.Mesh(capG, darkSteelMat);
    c1.position.z = 0.52;
    const c2 = new THREE.Mesh(capG, darkSteelMat);
    c2.position.z = -0.52;
    roller.add(c1, c2);
    scene.add(roller);
    return roller;
  }
  // Two real machined guide rollers positioned cleanly BEHIND the curved film strip (zero clipping!)
  addRoller(-1.25, -0.82, -0.92);
  addRoller(1.85, 0.18, -0.92);

  // World-space anchor on metal rim for Rack Focus start (F216)
  const rimFocusWorld = new THREE.Vector3(-1.05, -0.45, -0.62);

  // =========================================================================
  // 2. HERO 35MM BACKLIT CELLULOID STRIP (Diagonally across frame, -11.5° tilt!)
  // =========================================================================
  // High-res 4096x1024 RGBA strip canvas with REAL transparent sprocket holes (alphaTest!)
  // and crisp 3-cell story sequence: [closeup] | [36A STATION (hero!)] | [macro_eye]
  const stripCanvas = document.createElement("canvas");
  stripCanvas.width = 4096;
  stripCanvas.height = 1024;
  const sctx = stripCanvas.getContext("2d");

  const emissiveCanvas = document.createElement("canvas");
  emissiveCanvas.width = 4096;
  emissiveCanvas.height = 1024;
  const ectx = emissiveCanvas.getContext("2d");

  function drawStripTextures() {
    sctx.clearRect(0, 0, 4096, 1024);
    ectx.fillStyle = "#000000";
    ectx.fillRect(0, 0, 4096, 1024);

    // Dark translucent celluloid base
    sctx.fillStyle = "#121215";
    sctx.fillRect(0, 0, 4096, 1024);

    // Subtle film edge highlight
    sctx.fillStyle = "#2b2b30";
    sctx.fillRect(0, 0, 4096, 8);
    sctx.fillRect(0, 1016, 4096, 8);

    // Punch REAL transparent sprocket holes (alpha = 0) along top and bottom rails!
    const holeW = 62, holeH = 74, step = 128;
    for (let x = 32; x < 4096; x += step) {
      // Subtle bevel highlight around hole
      sctx.fillStyle = "#2d2d33";
      sctx.fillRect(x - 3, 35, holeW + 6, holeH + 6);
      sctx.fillRect(x - 3, 913, holeW + 6, holeH + 6);
      // Punch actual transparent hole!
      sctx.clearRect(x, 38, holeW, holeH);
      sctx.clearRect(x, 916, holeW, holeH);
    }

    // 4 large cinema cells along the 4096px strip (each cell 960px wide x 720px tall)
    // Cell 0: platform_closeup, Cell 1: platform_wide (HERO 36A STATION!), Cell 2: macro_eye, Cell 3: platform_closeup
    const cells = [
      { img: storyImages.platformClose, code: "35A", hero: false },
      { img: storyImages.platformWide,  code: "36A", hero: true  },
      { img: storyImages.eye,           code: "37A", hero: false },
      { img: storyImages.platformClose, code: "38A", hero: false },
    ];

    const cellW = 948;
    const cellH = 716;
    const gap = 72;
    const startX = 48;
    const cellY = 154;

    cells.forEach((c, idx) => {
      const fx = startX + idx * (cellW + gap);

      // Draw photograph cover-cropped cleanly into cell
      if (c.img && c.img.complete && c.img.naturalWidth > 0) {
        const iw = c.img.naturalWidth;
        const ih = c.img.naturalHeight;
        const sc = Math.max(cellW / iw, cellH / ih);
        const dw = iw * sc;
        const dh = ih * sc;
        const dx = fx + (cellW - dw) / 2;
        const dy = cellY + (cellH - dh) / 2;

        // Main albedo
        sctx.save();
        sctx.beginPath();
        sctx.rect(fx, cellY, cellW, cellH);
        sctx.clip();
        sctx.drawImage(c.img, dx, dy, dw, dh);
        sctx.restore();

        // Emissive backlight (makes film frames glow like real backlit 35mm!)
        ectx.save();
        ectx.beginPath();
        ectx.rect(fx, cellY, cellW, cellH);
        ectx.clip();
        ectx.globalAlpha = c.hero ? 0.72 : 0.45;
        ectx.drawImage(c.img, dx, dy, dw, dh);
        ectx.restore();
      }

      // Subtle micro film scratches across celluloid
      sctx.strokeStyle = "rgba(255,255,255,0.06)";
      sctx.lineWidth = 1.5;
      sctx.beginPath();
      sctx.moveTo(fx + 140, cellY);
      sctx.lineTo(fx + 144, cellY + cellH);
      sctx.stroke();

      // Crimson selection border baked cleanly onto Hero Cell 36A (never detaches!)
      if (c.hero) {
        sctx.strokeStyle = "#C60019";
        sctx.lineWidth = 10;
        sctx.strokeRect(fx + 5, cellY + 5, cellW - 10, cellH - 10);
        ectx.strokeStyle = "#FF3A42";
        ectx.lineWidth = 8;
        ectx.strokeRect(fx + 5, cellY + 5, cellW - 10, cellH - 10);
      }

      // Film edge code
      sctx.fillStyle = "#b08a52";
      sctx.font = "700 22px monospace";
      sctx.fillText(c.code, fx + 12, 138);
    });
  }

  drawStripTextures();
  const stripTex = new THREE.CanvasTexture(stripCanvas);
  stripTex.anisotropy = 16;
  stripTex.wrapS = THREE.RepeatWrapping;
  stripTex.wrapT = THREE.ClampToEdgeWrapping;
  stripTex.colorSpace = THREE.SRGBColorSpace;

  const stripEmissive = new THREE.CanvasTexture(emissiveCanvas);
  stripEmissive.anisotropy = 16;
  stripEmissive.wrapS = THREE.RepeatWrapping;
  stripEmissive.wrapT = THREE.ClampToEdgeWrapping;
  stripEmissive.colorSpace = THREE.SRGBColorSpace;

  // Gently curved diagonal 35mm film strip mesh spanning cleanly in front of the rollers (zero metal clipping!)
  // Width = 7.4 units, height = 1.85 units (exact 4:1 ratio matching 4096x1024!)
  const stripW = 7.6;
  const stripH = 1.90;
  const stripGeom = new THREE.PlaneGeometry(stripW, stripH, 96, 8);
  const posAttr = stripGeom.attributes.position;
  for (let i = 0; i < posAttr.count; i++) {
    const x = posAttr.getX(i);
    // Gentle organic cinema arch in Z so edges curve gracefully away from camera (creating natural DOF falloff!)
    const zCurve = -0.18 * (x / 3.8) * (x / 3.8);
    posAttr.setZ(i, zCurve);
  }
  stripGeom.computeVertexNormals();

  const stripMat = new THREE.MeshStandardMaterial({
    map: stripTex,
    emissive: new THREE.Color(0xffffff),
    emissiveMap: stripEmissive,
    emissiveIntensity: 0.75,
    metalness: 0.15,
    roughness: 0.24,
    alphaTest: 0.5,
    side: THREE.DoubleSide,
  });

  const stripGroup = new THREE.Group();
  // Positioned cleanly below V2 typography (centered ~y=1110 matching Mau-bo-cuc.png Frame 04!), tilted +11.5 deg
  stripGroup.position.set(0.0, -0.54, 0.20);
  stripGroup.rotation.set(0.04, -0.06, THREE.MathUtils.degToRad(11.5));
  scene.add(stripGroup);

  const stripMesh = new THREE.Mesh(stripGeom, stripMat);
  stripGroup.add(stripMesh);

  // =========================================================================
  // 3. POST-PROCESSING: EffectComposer -> RenderPass -> BokehPass -> OutputPass
  // =========================================================================
  const composer = new EffectComposer(renderer);
  const renderPass = new RenderPass(scene, camera);
  composer.addPass(renderPass);

  const bokehPass = new BokehPass(scene, camera, {
    focus: 5.0,
    aperture: 0.0020,
    maxblur: 0.009,
  });
  composer.addPass(bokehPass);
  composer.addPass(new OutputPass());

  // Helper: compute exact world-space center of Hero Cell 36A (normalized u_cell = (48 + 1020 + 474)/4096 = 0.3765)
  const HERO_CELL_U = (48 + 948 + 72 + 474) / 4096; // 0.3765

  function getHeroCellWorldPos(texOffsetX) {
    // On PlaneGeometry, UV.x = u_local + texOffsetX (mod 1). So Hero Cell is at u_local = HERO_CELL_U - texOffsetX
    let uLocal = HERO_CELL_U - texOffsetX;
    // Keep within [0, 1]
    uLocal = ((uLocal % 1) + 1) % 1;
    const localX = (uLocal - 0.5) * stripW;
    const localZ = -0.18 * (localX / 3.8) * (localX / 3.8);
    const pt = new THREE.Vector3(localX, 0, localZ);
    stripMesh.updateMatrixWorld(true);
    return stripMesh.localToWorld(pt);
  }

  // Deterministic render for ANY fractional frame in Scene 6 (F203–F266)
  function renderAtFrame(frame) {
    if (!renderAtFrame._texReady && storyImages.platformWide && storyImages.platformWide.complete && storyImages.eye && storyImages.eye.complete) {
      drawStripTextures();
      stripTex.needsUpdate = true;
      stripEmissive.needsUpdate = true;
      renderAtFrame._texReady = true;
    }

    // Strip scrolls from right to left and settles with Hero Cell 36A DEAD CENTER at u_local = 0.50!
    // u_local = HERO_CELL_U - offset => offset_final = HERO_CELL_U - 0.50 = -0.1235
    const pScroll = easePower3Out(rangeProgress(frame, 203, 238));
    const texOffset = lerp(-0.46, HERO_CELL_U - 0.50, pScroll);
    stripTex.offset.x = texOffset;
    stripEmissive.offset.x = texOffset;

    // Spin reel flanges smoothly synchronized with strip travel
    reelSpinGroup.rotation.z = -pScroll * 3.1;

    // World center of Hero Cell 36A right now
    const heroWorld = getHeroCellWorldPos(texOffset);

    // Camera choreography:
    // F203–215: Macro oblique view catching metal rim in lower-left while strip glides in
    // F215–235: Truck along strip, pitch down 8 deg, orbit 14 deg around Hero Cell 36A
    // F235–251: Hero Cell 36A centered ~(540, 1110), width ~690px, tilted ~11.5 deg, crisp focus!
    // F252–266: Push straight INTO Hero Cell 36A while leveling roll to 0 deg until edges fill 1080x1920!
    const pTruck = easePower2InOut(rangeProgress(frame, 203, 235));
    const pPush = easePower2In(rangeProgress(frame, 252, 266));

    // Base hero framing distance so cell (1.76 units wide) fills ~680/1080 of viewport width at FOV 31 deg (aspect 9/16)
    // At dist = 5.45, visible width = 2 * 5.45 * tan(15.5 deg) * (9/16) = 1.70 units -> cell fills ~690px!
    const dist = lerp(lerp(6.4, 5.45, pTruck), 1.48, pPush);
    const azDeg = lerp(lerp(-22, -4, pTruck), 0, pPush);
    const elDeg = lerp(lerp(10, 2, pTruck), 0, pPush);
    const az = THREE.MathUtils.degToRad(azDeg);
    const el = THREE.MathUtils.degToRad(elDeg);

    // Target starts slightly toward lower-left reel rim, locks onto heroWorld, then centers dead on heroWorld
    const target = new THREE.Vector3(
      lerp(lerp(-0.42, 0.0, pTruck), heroWorld.x, pPush),
      lerp(lerp(-0.34, -0.16, pTruck), heroWorld.y, pPush),
      lerp(lerp(-0.10, 0.20, pTruck), heroWorld.z, pPush)
    );

    camera.position.set(
      target.x + dist * Math.sin(az) * Math.cos(el),
      target.y + dist * Math.sin(el),
      target.z + dist * Math.cos(az) * Math.cos(el)
    );
    camera.lookAt(target);

    // Smoothly counter-roll the +11.5 deg strip tilt back to 0 deg horizon during F252-266 push-through!
    if (pPush > 0) {
      camera.rotation.z += THREE.MathUtils.degToRad(lerp(0, 11.5, easePower2InOut(pPush)));
    }

    camera.updateMatrixWorld(true);

    // TRUE 3D RACK FOCUS (F216–228): pull focus from glowing metal rim -> Hero Cell 36A!
    const dRim = focusDepth(camera, rimFocusWorld);
    const dHero = focusDepth(camera, heroWorld);
    const pRack = smoothstep(rangeProgress(frame, 216, 228));
    const currentFocus = lerp(dRim, dHero, pRack);

    bokehPass.uniforms["focus"].value = currentFocus;
    // Ease bokeh maxblur smoothly to 0 during F252–266 push-through so CRT match at F267 is razor sharp!
    bokehPass.uniforms["maxblur"].value = lerp(0.0085, 0.0, smoothstep(rangeProgress(frame, 252, 263)));
    bokehPass.uniforms["aperture"].value = lerp(0.0022, 0.0002, smoothstep(rangeProgress(frame, 252, 263)));

    composer.render();
  }

  return { renderAtFrame };
}
