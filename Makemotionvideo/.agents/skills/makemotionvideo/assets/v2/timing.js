// timing.js — Deterministic frame timing & easing curves for "MẮT NGƯỜI DỰNG" (360 frames @ 30fps)
export const FPS = 30;
export const TOTAL_FRAMES = 360;
export const DURATION = TOTAL_FRAMES / FPS; // 12.000s

export const SCENES = {
  s1: { start: 0,   end: 38  }, // 0.00 - 1.30s Mở bằng nghịch lý
  s2: { start: 39,  end: 94  }, // 1.30 - 3.17s Hiệu ứng
  s3: { start: 95,  end: 133 }, // 3.17 - 4.47s Điểm nhìn
  s4: { start: 134, end: 179 }, // 4.47 - 6.00s Dẫn mắt (hard match cut at F157)
  s5: { start: 180, end: 202 }, // 6.00 - 6.77s Tua lại
  s6: { start: 203, end: 266 }, // 6.77 - 8.90s Chọn đúng khung (3D Reel)
  s7: { start: 267, end: 341 }, // 8.90 - 11.40s Trở về bàn dựng
  s8: { start: 342, end: 359 }, // 11.40 - 12.00s Dấu chấm
};

export function clamp01(v) {
  return v < 0 ? 0 : v > 1 ? 1 : v;
}

export function rangeProgress(frame, fStart, fEnd) {
  if (fEnd <= fStart) return frame >= fStart ? 1 : 0;
  return clamp01((frame - fStart) / (fEnd - fStart));
}

export function easePower2In(t) {
  t = clamp01(t);
  return t * t;
}

export function easePower2Out(t) {
  t = clamp01(t);
  return 1 - (1 - t) * (1 - t);
}

export function easePower2InOut(t) {
  t = clamp01(t);
  return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
}

export function easePower3Out(t) {
  t = clamp01(t);
  return 1 - Math.pow(1 - t, 3);
}

export function easePower3In(t) {
  t = clamp01(t);
  return t * t * t;
}

export function easePower3InOut(t) {
  t = clamp01(t);
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
}

export function easeExpoOut(t) {
  t = clamp01(t);
  return t === 1 ? 1 : 1 - Math.pow(2, -10 * t);
}

// Monotone Fritsch-Carlson cubic Hermite spline matching Scene 7 pull-back targets:
// +0: 0%, +3: 27%, +6: 49%, +9: 63%, +18: 84%, +30: 95%, +48: 100%
const S7_KNOTS_X = [0, 3 / 48, 6 / 48, 9 / 48, 18 / 48, 30 / 48, 1];
const S7_KNOTS_Y = [0, 0.27, 0.49, 0.63, 0.84, 0.95, 1.0];

function buildMonotoneSpline(xs, ys) {
  const n = xs.length;
  const d = [];
  const h = [];
  for (let i = 0; i < n - 1; i++) {
    h[i] = xs[i + 1] - xs[i];
    d[i] = (ys[i + 1] - ys[i]) / h[i];
  }
  const m = new Array(n).fill(0);
  m[0] = d[0];
  m[n - 1] = d[n - 2];
  for (let i = 1; i < n - 1; i++) {
    if (d[i - 1] * d[i] <= 0) {
      m[i] = 0;
    } else {
      const w1 = 2 * h[i] + h[i - 1];
      const w2 = h[i] + 2 * h[i - 1];
      m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]);
    }
  }
  return function evalSpline(x) {
    x = clamp01(x);
    if (x <= xs[0]) return ys[0];
    if (x >= xs[n - 1]) return ys[n - 1];
    let i = 0;
    while (i < n - 2 && x > xs[i + 1]) i++;
    const t = (x - xs[i]) / h[i];
    const t2 = t * t;
    const t3 = t2 * t;
    const h00 = 2 * t3 - 3 * t2 + 1;
    const h10 = t3 - 2 * t2 + t;
    const h01 = -2 * t3 + 3 * t2;
    const h11 = t3 - t2;
    return h00 * ys[i] + h10 * h[i] * m[i] + h01 * ys[i + 1] + h11 * h[i] * m[i + 1];
  };
}

export const easeScene7Pullback = buildMonotoneSpline(S7_KNOTS_X, S7_KNOTS_Y);

export function lerp(a, b, t) {
  return a + (b - a) * t;
}
