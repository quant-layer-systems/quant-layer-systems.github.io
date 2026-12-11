/* aristocrat.js — the ambient layers every page shares, plus the menu groups. Progressive only.
   Back canvas (behind the backdrops): haze, beam. Front canvas: scan, ornaments, sparkles, trail.
   DOM layer: floating 3D diamonds on the side gutters. */
(function () {
  "use strict";

  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const GOLD = ["rgba(201,162,75,", "rgba(232,199,122,", "rgba(246,230,176,", "rgba(138,106,47,"];
  const rand = Math.random;
  const pick = (n) => GOLD[Math.floor(rand() * n)];

  /* Floating 3D diamonds — fixed in the side gutters, drifting by CSS keyframes. */
  function floatingDiamonds() {
    const SRC = "https://pub-9b53b1a788f04362a42830e4a93f0ed2.r2.dev/spline-objects/aristocratic-diamond.png";
    const spots = [
      ["22%", "left", "1.5%", 60, 0, 14], ["16%", "right", "2%", 44, 2, 18],
      ["46%", "left", "2.5%", 80, 5, 22], ["58%", "right", "1.5%", 54, 1, 16],
      ["80%", "left", "1%", 40, 7, 20], ["34%", "right", "3%", 70, 3, 24],
      ["84%", "right", "2.5%", 46, 4, 19], ["64%", "left", "3.5%", 50, 6, 17],
    ];
    for (const [top, side, off, size, delay, dur] of spots) {
      const img = document.createElement("img");
      img.src = SRC;
      img.alt = "";
      img.className = "floating-diamond";
      img.setAttribute("aria-hidden", "true");
      Object.assign(img.style, {
        position: "fixed", zIndex: "0", pointerEvents: "none", opacity: "0.3",
        top, [side]: off, width: size + "px", height: "auto",
        animation: `diamond-float ${dur}s ease-in-out ${delay}s infinite`,
        filter: "drop-shadow(0 0 16px rgba(201,162,75,0.25))",
      });
      document.body.appendChild(img);
    }
  }

  if (!reduced) floatingDiamonds();

  /* Two canvases: the back one (haze, beam) sits behind the page backdrops, the front one
     (scan, ornaments, sparkles, trail) above them; content stays on top of both. */
  function stage(z) {
    const c = document.createElement("canvas");
    c.className = "haze";
    c.style.zIndex = z;
    c.setAttribute("aria-hidden", "true");
    document.body.prepend(c);
    return c.getContext("2d");
  }
  const back = stage("-2");
  const front = stage("-1");
  if (!back || !front) return;
  let ctx = back;

  /* Shared stage: viewport size and frame clock. */
  const S = { W: 0, H: 0, t: 0 };

  function diamond(cx, cy, size) {
    ctx.beginPath();
    ctx.moveTo(cx, cy - size);
    ctx.lineTo(cx + size * 0.6, cy);
    ctx.lineTo(cx, cy + size);
    ctx.lineTo(cx - size * 0.6, cy);
    ctx.closePath();
  }

  function glow(x, y, r, rgba) {
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, rgba);
    g.addColorStop(1, "rgba(201,162,75,0)");
    ctx.fillStyle = g;
    ctx.fillRect(x - r, y - r, r * 2, r * 2);
  }

  /* Each layer may define init() (start and resize) and draws itself in draw(). */

  /* Haze — warm gold light pooling at the beam's two ends, drifting slowly. */
  const haze = {
    draw() {
      const t = S.t * 0.003;
      const R = Math.max(S.W, S.H);
      const k = 0.8 + 0.2 * Math.sin(t * 1.7);
      glow((0.12 + 0.04 * Math.sin(t)) * S.W, 0.88 * S.H, 0.55 * R, "rgba(201,162,75," + (0.13 * k).toFixed(3) + ")");
      glow(0.88 * S.W, (0.12 + 0.04 * Math.cos(t)) * S.H, 0.5 * R, "rgba(201,162,75," + (0.1 * k).toFixed(3) + ")");
    },
  };

  /* Beam — the diagonal gold light (beam.webp, built by scripts/anim/beam.py), breathing,
     with a glint running along its centre line from the bottom-left to the top-right. */
  const beam = {
    Y0: 0.935,
    Y1: 0.03,
    img: Object.assign(new Image(), { src: "/media/derived/web/beam.webp" }),
    draw() {
      if (!this.img.complete || !this.img.naturalWidth) return;
      const b = 0.5 + 0.5 * Math.sin(S.t * 0.006);
      ctx.save();
      ctx.globalCompositeOperation = "screen";
      ctx.globalAlpha = 0.25 + 0.15 * b;
      ctx.drawImage(this.img, 0, 0, S.W, S.H);
      ctx.globalAlpha = 1;
      const p = ((S.t * 0.0009) % 1.4) - 0.2;
      glow(p * S.W, (this.Y0 + (this.Y1 - this.Y0) * p) * S.H, 120, "rgba(246,230,176,0.22)");
      ctx.restore();
    },
  };

  /* Scan — a pale horizontal line that sweeps down the screen, then rests 12 s. */
  const scan = {
    y: -40,
    rest: 0,
    draw() {
      if (this.rest > 0) { this.rest--; return; }
      this.y += 2.5;
      const g = ctx.createLinearGradient(0, this.y - 60, 0, this.y + 60);
      g.addColorStop(0, "rgba(201,162,75,0)");
      g.addColorStop(0.48, "rgba(246,230,176,0)");
      g.addColorStop(0.5, "rgba(246,230,176,0.18)");
      g.addColorStop(0.52, "rgba(246,230,176,0)");
      g.addColorStop(1, "rgba(201,162,75,0)");
      ctx.fillStyle = g;
      ctx.fillRect(0, this.y - 60, S.W, 120);
      if (this.y > S.H + 80) { this.y = -40; this.rest = 720; }
    },
  };

  /* Ornaments — large translucent diamonds drifting slowly across the screen. */
  const ornaments = {
    list: [],
    make() {
      return {
        x: rand() * S.W, y: rand() * S.H, size: rand() * 9 + 5,
        vx: (rand() - 0.5) * 0.15, vy: (rand() - 0.5) * 0.15,
        alpha: rand() * 0.12 + 0.08, rotation: rand() * Math.PI * 2,
        rotSpeed: (rand() - 0.5) * 0.004, gold: pick(3),
      };
    },
    init() { this.list = Array.from({ length: 15 }, () => this.make()); },
    draw() {
      for (const o of this.list) {
        o.x += o.vx;
        o.y += o.vy;
        o.rotation += o.rotSpeed;
        if (o.x < -40) o.x = S.W + 40;
        if (o.x > S.W + 40) o.x = -40;
        if (o.y < -40) o.y = S.H + 40;
        if (o.y > S.H + 40) o.y = -40;
        ctx.save();
        ctx.translate(o.x, o.y);
        ctx.rotate(o.rotation);
        ctx.globalAlpha = o.alpha;
        ctx.fillStyle = o.gold + o.alpha.toFixed(3) + ")";
        diamond(0, 0, o.size);
        ctx.fill();
        ctx.strokeStyle = ctx.fillStyle;
        ctx.lineWidth = 0.5;
        ctx.stroke();
        ctx.restore();
      }
    },
  };

  /* Sparkles — gold dust rising and fading, some as tiny diamonds that flash. */
  const sparkles = {
    list: [],
    make(anywhere) {
      return {
        x: rand() * S.W, y: anywhere ? rand() * S.H : S.H + 20,
        r: rand() * 1.8 + 0.4, vx: (rand() - 0.5) * 0.5, vy: -(rand() * 0.8 + 0.15),
        alpha: rand() * 0.4 + 0.12, life: rand() * 600 + 300, age: 0, gold: pick(4),
        diamond: rand() < 0.25, rotation: rand() * Math.PI * 2, rotSpeed: (rand() - 0.5) * 0.02,
      };
    },
    init() { this.list = Array.from({ length: 150 }, () => this.make(true)); },
    draw() {
      const list = this.list;
      for (let i = 0; i < list.length; i++) {
        const p = list[i];
        p.x += p.vx;
        p.y += p.vy;
        p.rotation += p.rotSpeed;
        p.age++;
        const fade = 1 - p.age / p.life;
        if (fade <= 0 || p.y < -30 || p.x < -30 || p.x > S.W + 30) {
          list[i] = this.make(false);
          continue;
        }
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.globalAlpha = p.alpha * fade;
        if (p.diamond) {
          ctx.rotate(p.rotation);
          ctx.fillStyle = p.gold + Math.min(0.7, fade * 1.2).toFixed(3) + ")";
          diamond(0, 0, p.r);
        } else {
          ctx.beginPath();
          ctx.arc(0, 0, p.r, 0, Math.PI * 2);
          ctx.fillStyle = p.gold + Math.min(0.7, fade).toFixed(3) + ")";
        }
        ctx.fill();
        if (p.age % 40 < 2 && p.r > 1.2) {
          ctx.fillStyle = "rgba(246,230,176," + Math.min(0.9, fade * 3).toFixed(3) + ")";
          diamond(0, 0, p.r * 2.5);
          ctx.fill();
        }
        ctx.restore();
      }
    },
  };

  /* Trail — small diamonds following the pointer. */
  const trail = {
    list: [],
    add(x, y) {
      this.list.push({ x, y, age: 0 });
      if (this.list.length > 14) this.list.shift();
    },
    draw() {
      for (let i = this.list.length - 1; i >= 0; i--) {
        const t = this.list[i];
        if (++t.age > 40) { this.list.splice(i, 1); continue; }
        const fade = 1 - t.age / 40;
        ctx.save();
        ctx.translate(t.x, t.y);
        ctx.globalAlpha = fade * 0.12;
        ctx.fillStyle = "rgba(246,230,176," + (fade * 0.12).toFixed(3) + ")";
        diamond(0, 0, 3 + fade * 2);
        ctx.fill();
        ctx.restore();
      }
    },
  };

  /* Reduced motion keeps the still light (haze and beam) and drops everything that moves. */
  const GROUPS = [[back, [haze, beam]], [front, reduced ? [] : [scan, ornaments, sparkles, trail]]];

  function resize() {
    S.W = window.innerWidth;
    S.H = window.innerHeight;
    for (const [c] of GROUPS) {
      c.canvas.width = S.W;
      c.canvas.height = S.H;
    }
  }

  function paint() {
    for (const [c, layers] of GROUPS) {
      ctx = c;
      ctx.clearRect(0, 0, S.W, S.H);
      for (const layer of layers) layer.draw();
    }
  }

  resize();
  for (const [, layers] of GROUPS) for (const layer of layers) if (layer.init) layer.init();

  if (reduced) {
    beam.img.addEventListener("load", paint);
    window.addEventListener("resize", () => { resize(); paint(); });
    paint();
    return;
  }

  window.addEventListener("resize", resize);
  window.addEventListener("mousemove", (e) => trail.add(e.clientX, e.clientY));
  window.addEventListener("touchmove", (e) => trail.add(e.touches[0].clientX, e.touches[0].clientY));

  (function frame() {
    S.t++;
    paint();
    requestAnimationFrame(frame);
  })();
})();

/* Menu groups: one open at a time; an outside click or Escape closes them. */
(function () {
  "use strict";
  const groups = document.querySelectorAll(".nav-group details");
  const close = (keep) => groups.forEach((d) => { if (d !== keep) d.open = false; });
  groups.forEach((d) => d.addEventListener("toggle", () => { if (d.open) close(d); }));
  document.addEventListener("click", (e) => { if (!e.target.closest(".nav-group")) close(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });
})();

// Mail buttons: if no mail client takes focus shortly after the click, go to the fallback page instead.
document.addEventListener("click", (e) => {
  const a = e.target.closest("a[data-fallback]");
  if (!a) return;
  let left = false;
  const gone = () => { left = true; };
  window.addEventListener("blur", gone, { once: true });
  document.addEventListener("visibilitychange", gone, { once: true });
  setTimeout(() => {
    window.removeEventListener("blur", gone);
    document.removeEventListener("visibilitychange", gone);
    if (!left && document.hasFocus()) location.href = a.dataset.fallback;
  }, 1200);
});
