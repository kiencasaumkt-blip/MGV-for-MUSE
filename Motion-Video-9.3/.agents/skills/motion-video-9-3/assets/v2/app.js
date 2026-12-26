// app.js — Neon V2 Deterministic Engine (Manrope/Newsreader/Barlow, 2.5D DOF & Rack Focus,
// Rebuilt Three.js PBR + BokehPass 3D Reel, Center-Locked Typography for 144° Shutter Motion Blur)
import {
  DURATION,
  rangeProgress,
  easePower2In,
  easePower2Out,
  easePower2InOut,
  easePower3Out,
  easeScene7Pullback,
  lerp,
} from "./timing.js";
import { loadV2Fonts, typeAt } from "./motion-v2.mjs";
import { createReel3DV2 } from "./reel3d-v2.js";

const $ = (id) => document.getElementById(id);

function loadImg(src) {
  const img = new Image();
  img.src = src;
  return img;
}

const storyImages = {
  eye: loadImg("assets/cutout/macro_eye.png"),
  platformWide: loadImg("assets/cutout/platform_wide.png"),
  platformClose: loadImg("assets/cutout/platform_closeup.png"),
  editor: loadImg("assets/cutout/editor_desk.png"),
};

const reel3d = createReel3DV2($("s6-canvas"), storyImages);

const scenes = {
  s1: $("scene-1"),
  s2: $("scene-2"),
  s3: $("scene-3"),
  s4: $("scene-4"),
  s5: $("scene-5"),
  s6: $("scene-6"),
  s7: $("scene-7"),
  s8: $("scene-8"),
};

function showOnly(activeKey) {
  for (const [k, el] of Object.entries(scenes)) {
    el.style.opacity = k === activeKey ? "1" : "0";
    el.style.zIndex = k === activeKey ? "10" : "1";
  }
}

// Render at fractional motion time `t` while keeping readable typography evaluated at center frame `tf`
// so 6-sample shutter motion blur blurs fast-moving camera/3D/bg layers without smearing readable text!
export function renderAtFrame(t, tf = t) {
  const f = Math.max(0, Math.min(359.999, t));
  const fText = Math.max(0, Math.min(359.999, tf));

  // ==================== SCENE 1: F000–038 ====================
  if (f < 39) {
    showOnly("s1");

    // F000–031: dolly in 8% + slight truck right (4-plane parallax: bg 13px, red 35px, subject 66px, fg 90px)
    const pMove = easePower2Out(rangeProgress(f, 0, 31));
    const pWhip = easePower2In(rangeProgress(f, 32, 39));

    const scale = lerp(1.0, 1.08, pMove);
    const bgX = -13 * pMove - 300 * pWhip;
    const redX = -35 * pMove - 560 * pWhip;
    const subX = -66 * pMove - 1140 * pWhip;
    const fgX = -90 * pMove - 1480 * pWhip;

    $("s1-bg-layer").style.transform = `translate3d(${bgX.toFixed(2)}px, 0, 0) scale(${lerp(1, 1.03, pMove).toFixed(4)})`;
    $("s1-red-circle").style.transform = `translate3d(${redX.toFixed(2)}px, 0, 0) scale(${lerp(0.92, 1.03, pMove).toFixed(4)})`;
    $("s1-subject-group").style.transform = `translate3d(${subX.toFixed(2)}px, 0, 0) scale(${scale.toFixed(4)})`;
    $("s1-fg-corner").style.transform = `translate3d(${fgX.toFixed(2)}px, 0, 0) skewX(-18deg)`;

    // Distinct Scene 1 typography: lead glides in from left edge (F003-009), question pulls into focus (F009-016)
    typeAt($("s1-lead"), fText, 3, 31, { duration: 6, tail: 5, x: -42, y: 0, blur: 6, zoom: 1.0 });
    typeAt($("s1-keyword"), fText, 9, 32, { duration: 7, tail: 5, x: 0, y: 12, blur: 11, zoom: 0.97 });
    return;
  }

  // ==================== SCENE 2: F039–094 ====================
  if (f < 95) {
    showOnly("s2");

    const pEnter = easePower3Out(rangeProgress(f, 39, 48));
    const pDiag = easePower2InOut(rangeProgress(f, 48, 81));
    const pExit = easePower2In(rangeProgress(f, 82, 95));

    // Diagonal multi-plane drift (bg 15px, frame 45px, brain 80px)
    const bgX = lerp(280, 0, pEnter) - 15 * pDiag;
    const bgY = -10 * pDiag - 340 * pExit;
    $("s2-geo-svg").style.transform = `translate3d(${bgX.toFixed(2)}px, ${bgY.toFixed(2)}px, 0)`;

    const frameX = lerp(820, 0, pEnter) - 45 * pDiag;
    const frameY = -22 * pDiag - 960 * pExit;
    $("s2-frame-group").style.transform = `translate3d(${frameX.toFixed(2)}px, ${frameY.toFixed(2)}px, 0)`;

    // White accent square glides along top/right edges of red frame
    const pSq = easePower2InOut(rangeProgress(f, 41, 62));
    const sqX = pSq < 0.7 ? lerp(323, 903, pSq / 0.7) : 903;
    const sqY = pSq < 0.7 ? 627 : lerp(627, 740, (pSq - 0.7) / 0.3);
    $("s2-white-sq").style.transform = `translate3d(${sqX.toFixed(2)}px, ${sqY.toFixed(2)}px, 0)`;

    // Plaster brain slides in + RACK FOCUS sharp 7px -> 0px over F046–058!
    const pBrainIn = easePower3Out(rangeProgress(f, 39, 58));
    const brainX = lerp(-680, 0, pBrainIn) - 80 * pDiag;
    const brainY = -30 * pDiag - 1260 * pExit;
    const brainBlur = lerp(7.0, 0.0, easePower2Out(rangeProgress(f, 46, 58)));
    $("s2-brain-img").style.transform = `translate3d(${brainX.toFixed(2)}px, ${brainY.toFixed(2)}px, 0)`;
    $("s2-brain-img").style.filter = brainBlur < 0.1 ? "none" : `blur(${brainBlur.toFixed(2)}px)`;

    // Typography: lead F044-051, keyword F054-062 with horizontal clip + blur 6->0
    typeAt($("s2-lead"), fText, 44, 80, { duration: 7, tail: 5, x: 0, y: 18, blur: 6, zoom: 1.0 });
    typeAt($("s2-keyword"), fText, 54, 81, { duration: 8, tail: 5, x: -24, y: 0, blur: 6, zoom: 0.99 });
    const pClip = easePower3Out(rangeProgress(fText, 54, 62));
    $("s2-keyword").style.clipPath = `inset(-20% ${(1 - pClip) * 100}% -20% 0%)`;
    $("s2-text-group").style.transform = `translate3d(0, ${(-760 * pExit).toFixed(2)}px, 0)`;

    // Foreground out-of-focus giant "HIỆU ỨNG" peeking at bottom (blur 11px), accelerates up F082-094 to wipe to black!
    const giantX = lerp(120, -180, pDiag);
    const giantY = -2050 * pExit;
    const giantBlur = lerp(11.5, 4.0, pExit);
    $("s2-giant-text").style.transform = `translate3d(${giantX.toFixed(2)}px, ${giantY.toFixed(2)}px, 0)`;
    $("s2-giant-text").style.filter = `blur(${giantBlur.toFixed(1)}px)`;
    $("s2-black-curtain").style.transform = `translate3d(0, ${giantY.toFixed(2)}px, 0)`;
    return;
  }

  // ==================== SCENE 3: F095–133 ====================
  if (f < 134) {
    showOnly("s3");

    // RACK FOCUS iris sharp F098–108 (blur 9->0), then purposeful horizontal pan & dolly into pupil F120–133!
    const pEyeFade = easePower3Out(rangeProgress(f, 95, 102));
    const pIrisFocus = easePower2Out(rangeProgress(f, 98, 108));
    const pPan = easePower2InOut(rangeProgress(f, 106, 122));
    const pDolly = easePower2In(rangeProgress(f, 120, 134));

    const eyeBlur = lerp(9.0, 0.0, pIrisFocus);
    const eyePanX = lerp(-24, 34, pPan);
    const eyeScale = lerp(1.04, 1.0, pEyeFade) * lerp(1.0, 2.85, pDolly);

    $("s3-eye-wrap").style.opacity = pEyeFade.toFixed(3);
    $("s3-eye-wrap").style.transform = `translate3d(${eyePanX.toFixed(2)}px, 0, 0) scale(${eyeScale.toFixed(4)})`;
    $("s3-eye-wrap").style.filter = eyeBlur < 0.1 ? "none" : `blur(${eyeBlur.toFixed(2)}px)`;

    // Editorial horizontal rule draws in left of "phim."
    const pRule = easePower3Out(rangeProgress(fText, 102, 111)) * (1 - easePower2In(rangeProgress(fText, 122, 127)));
    $("s3-rule").style.transform = `scaleX(${pRule.toFixed(4)})`;

    // Text follows iris focus by 3 frames!
    typeAt($("s3-lead"), fText, 101, 121, { duration: 7, tail: 5, x: 0, y: 18, blur: 8, zoom: 1.0 });
    typeAt($("s3-keyword"), fText, 104, 122, { duration: 7, tail: 5, x: 0, y: 24, blur: 10, zoom: 0.98 });

    // Iris portal from pupil revealing wide station (F124–133)
    const pPortal = easePower2In(rangeProgress(f, 124, 134));
    const radius = lerp(0, 1550, pPortal);
    $("s3-portal").style.clipPath = `circle(${radius.toFixed(1)}px at 540px 725px)`;
    return;
  }

  // ==================== SCENE 4: F134–179 (3-LAYER 2.5D PARALLAX + RACK FOCUS) ====================
  if (f < 180) {
    showOnly("s4");

    if (f < 157) {
      // Wide 3-layer 2.5D shot (F134–156)
      $("s4-bg-plane").style.opacity = "1";
      $("s4-person-plane").style.opacity = "1";
      $("s4-pillar-plane").style.opacity = "1";
      $("s4-close-wrap").style.opacity = "0";

      const pMove = easePower2Out(rangeProgress(f, 134, 156));
      const pRack = easePower2InOut(rangeProgress(f, 136, 145)); // Rack focus pillar -> person!

      // Distant canopy moves 12px, person 38px, near pillar 125px (converging lines stay locked!)
      const bgScale = lerp(1.0, 1.12, pMove);
      const bgX = -12 * pMove;
      const bgBlur = lerp(1.5, 2.5, pRack);
      $("s4-bg-plane").style.transform = `translate3d(${bgX.toFixed(2)}px, 0, 0) scale(${bgScale.toFixed(4)})`;
      $("s4-bg-plane").style.filter = `blur(${bgBlur.toFixed(2)}px)`;

      const pScale = lerp(1.0, 1.16, pMove);
      const pX = -38 * pMove;
      const pBlur = lerp(7.5, 0.0, pRack); // pulls RAZOR SHARP onto person!
      $("s4-person-plane").style.transform = `translate3d(${pX.toFixed(2)}px, 0, 0) scale(${pScale.toFixed(4)})`;
      $("s4-person-plane").style.filter = pBlur < 0.1 ? "none" : `blur(${pBlur.toFixed(2)}px)`;

      const fgScale = lerp(1.0, 1.24, pMove);
      const fgX = -125 * pMove;
      const fgBlur = lerp(0.5, 11.0, pRack); // near pillar softens into foreground bokeh!
      $("s4-pillar-plane").style.transform = `translate3d(${fgX.toFixed(2)}px, 0, 0) scale(${fgScale.toFixed(4)})`;
      $("s4-pillar-plane").style.filter = `blur(${fgBlur.toFixed(2)}px)`;
    } else {
      // HARD MATCH CUT at F157 (ZERO dissolve, NO red dot on cheek, sharp face + soft DOF bg!)
      $("s4-bg-plane").style.opacity = "0";
      $("s4-person-plane").style.opacity = "0";
      $("s4-pillar-plane").style.opacity = "0";
      $("s4-close-wrap").style.opacity = "1";

      const pSlide = easePower3Out(rangeProgress(f, 157, 179));
      const slideX = lerp(0, -60, pSlide);
      $("s4-close-wrap").style.transform = `translate3d(${slideX.toFixed(2)}px, 0, 0)`;
    }

    // Typography: "dẫn mắt bạn" cleanly over dark canopy / outside hair silhouette
    typeAt($("s4-keyword"), fText, 139, 174, { duration: 7, tail: 5, x: 0, y: 20, blur: 9, zoom: 0.985 });
    typeAt($("s4-tail"), fText, 144, 174, { duration: 7, tail: 5, x: 16, y: 0, blur: 8, zoom: 0.985 });
    return;
  }

  // ==================== SCENE 5: F180–202 ====================
  if (f < 203) {
    showOnly("s5");

    // Diagonal +11.5° strip matching Scene 6 angle & travel direction!
    const pSweep = easePower3Out(rangeProgress(f, 180, 185));
    const stripY = lerp(680, 0, pSweep);
    $("s5-strip-rot").style.transform = `translate3d(0, ${stripY.toFixed(2)}px, 0) rotate(-11.5deg)`;

    const pRewind = easePower3Out(rangeProgress(f, 180, 198));
    const pDrift = rangeProgress(f, 198, 203);
    const trackX = lerp(-1560, -180, pRewind) + lerp(0, 48, pDrift);
    $("s5-strip-track").style.transform = `translate3d(${trackX.toFixed(2)}px, 0, 0)`;

    // "TUA LẠI." Barlow 162px right-aligned sliding backward horizontally 44px in 5 frames, stopping sharp!
    typeAt($("s5-keyword"), fText, 180, 198, { duration: 5, tail: 4, x: 44, y: 0, blur: 8, zoom: 1.0 });
    return;
  }

  // ==================== SCENE 6: F203–266 (REBUILT 3D PBR + BOKEH REEL) ====================
  if (f < 267) {
    showOnly("s6");

    // Render Three.js PBR + RoomEnvironment + BokehPass 3D film reel at fractional motion time `f`
    reel3d.renderAtFrame(f);

    // Outside-WebGL razor-sharp typography (F205-214 lead, F226-234 CHUYỂN CẢNH., exit before F257!)
    typeAt($("s6-lead-1"), fText, 205, 251, { duration: 7, tail: 5, x: 0, y: 18, blur: 8, zoom: 0.99 });
    typeAt($("s6-lead-2"), fText, 207, 251, { duration: 7, tail: 5, x: 14, y: 18, blur: 9, zoom: 0.99 });
    typeAt($("s6-keyword"), fText, 226, 251, { duration: 8, tail: 5, x: 0, y: 26, blur: 10, zoom: 0.98 });

    const pCode = (1 - rangeProgress(fText, 251, 256)) * rangeProgress(fText, 204, 210);
    $("s6-bottom-code").style.opacity = (pCode * 0.55).toFixed(3);
    return;
  }

  // ==================== SCENE 7: F267–341 ====================
  if (f < 342) {
    showOnly("s7");

    // Stage A (F267–284): Native-1080p Macro CRT bezel pullback (NO blurry 8.6x upscale!)
    // Focus pulls from glass reflection onto bezel; red play button appears ONLY once bezel is visible!
    const pMacro = easePower2InOut(rangeProgress(f, 267, 284));
    const macroScale = lerp(1.18, 0.52, pMacro);
    const macroCross = rangeProgress(f, 280, 286); // clean rapid handoff to 2.5D desk pullback
    $("s7-macro-crt").style.opacity = (1 - macroCross).toFixed(3);
    $("s7-macro-crt").style.transform = `scale(${macroScale.toFixed(4)})`;

    // Play button reveals smoothly once CRT bezel is visible (F273–279)
    const pPlay = easePower3Out(rangeProgress(f, 273, 279));
    $("s7-macro-play").style.opacity = pPlay.toFixed(3);
    $("s7-macro-play").style.transform = `scale(${lerp(0.75, 1.0, pPlay).toFixed(3)})`;

    // Stage B (F284–332): 2.5D Desk pullback with EXACT Ref 2 monotone deceleration spline!
    // +9/48 -> 63%, +30/48 -> 95%, +48/48 -> 100%, plus lateral parallax & rack focus CRT -> editor head!
    const pPull = easeScene7Pullback(rangeProgress(f, 284, 332));
    const deskScale = lerp(2.55, 1.0, pPull);
    const deskShiftX = lerp(95, 0, pPull);
    $("s7-desk-stage").style.transform = `translate3d(${deskShiftX.toFixed(2)}px, 0, 0) scale(${deskScale.toFixed(4)})`;

    // Subtle rack focus onto editor head (F284–306)
    const pHeadFocus = easePower2Out(rangeProgress(f, 284, 306));
    const headBlur = lerp(4.5, 0.0, pHeadFocus);
    $("s7-editor-wrap").style.filter = headBlur < 0.1 ? "none" : `blur(${headBlur.toFixed(2)}px)`;

    // Lowered crimson circle behind shoulder (NEVER collides with text!)
    const pCirc = easePower3Out(rangeProgress(f, 296, 324));
    const circX = lerp(-40, 0, pPull);
    $("s7-red-circle").style.opacity = pCirc.toFixed(3);
    $("s7-red-circle").style.transform = `translate3d(${circX.toFixed(2)}px, 0, 0) scale(${lerp(0.82, 1.0, pCirc).toFixed(4)})`;

    // Typography: "kể câu chuyện của" exits cleanly before F342, "chính mình." holds rock-steady into Scene 8!
    typeAt($("s7-lead"), fText, 276, 336, { duration: 8, tail: 5, x: 0, y: 20, blur: 8, zoom: 1.0 });
    typeAt($("s7-keyword"), fText, 303, 999, { duration: 9, tail: 5, x: 0, y: 24, blur: 10, zoom: 0.985 });
    return;
  }

  // ==================== SCENE 8: F342–359 ====================
  showOnly("s8");
  // "chính mình." stays locked at exact coordinates, flips to #FBF6ED italic + #FF5357 coral dot!
  // Dot does 1 very subtle pulse (F342–347) then holds razor sharp to F359
  const pPulse = rangeProgress(f, 342, 347);
  const pulse = 1.0 + Math.sin(pPulse * Math.PI) * 0.12;
  $("s8-dot").style.transform = `scale(${pulse.toFixed(4)})`;
}

// Register single paused GSAP timeline (t * 30 clamped to 359 to match offline seek!)
const tl = gsap.timeline({ paused: true });
const dummy = { t: 0 };
tl.to(dummy, {
  t: DURATION,
  duration: DURATION,
  ease: "none",
  onUpdate: () => {
    const f = Math.min(359, tl.time() * 30);
    renderAtFrame(f, f);
  },
});

window.__timelines = window.__timelines || {};
window.__timelines["mat-nguoi-dung-v2"] = tl;
window.__seekToFrame = (t, tf = t) => renderAtFrame(t, tf);

// Wait for real local TTF fonts (ManropeV2, NewsV2, BarlowV2) before signaling ready!
loadV2Fonts().then(() => {
  renderAtFrame(0, 0);
  window.__v2Ready = true;
});
