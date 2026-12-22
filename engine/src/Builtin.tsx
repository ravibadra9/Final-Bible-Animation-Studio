import React from "react";
import { AbsoluteFill } from "remotion";

/** Backgrounds drawn in code, so study scenes need no image: grid board, old Bible page, wooden desk, night sky, glory. */
/** Light and effect layers placed over a scene: x,y = centre (frame fractions), h = size (fraction of height). */
export const FxLayer: React.FC<{ kind: string; f: number; W: number; H: number; x: number; y: number; h: number; color?: string }> = ({ kind, f, W, H, x, y, h, color }) => {
  const u = H / 1080;
  const cx = x * W, cy = y * H, r = Math.max(0.1, h) * H;
  switch (kind) {
    case "spotlight": // cone of light from above onto a point
      return (
        <svg width={W} height={H} style={{ position: "absolute", mixBlendMode: "screen" }}>
          <defs><linearGradient id="sl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFF6D8" stopOpacity="0.75" /><stop offset="1" stopColor="#FFF6D8" stopOpacity="0.08" /></linearGradient></defs>
          <path d={`M ${cx - r * 0.12} 0 L ${cx + r * 0.12} 0 L ${cx + r * 0.55} ${cy} L ${cx - r * 0.55} ${cy} Z`} fill="url(#sl)" style={{ filter: `blur(${10 * u}px)` }} />
          <ellipse cx={cx} cy={cy} rx={r * 0.55} ry={r * 0.08} fill="#FFF6D8" opacity={0.35} style={{ filter: `blur(${14 * u}px)` }} />
        </svg>
      );
    case "burst": { // radial light burst around a point (the Spirit / a revelation), thick rays slowly turning
      const rot = f * 0.6;
      return (
        <AbsoluteFill style={{ mixBlendMode: "screen" }}>
          <AbsoluteFill style={{ background: `repeating-conic-gradient(from ${rot}deg at ${x * 100}% ${y * 100}%, rgba(255,250,235,0.85) 0deg 5deg, rgba(255,250,235,0) 5deg 30deg)`,
            maskImage: `radial-gradient(circle at ${x * 100}% ${y * 100}%, black ${r * 0.15}px, transparent ${r}px)`,
            WebkitMaskImage: `radial-gradient(circle at ${x * 100}% ${y * 100}%, black ${r * 0.15}px, transparent ${r}px)`, filter: `blur(${4 * u}px)` }} />
          <div style={{ position: "absolute", left: cx - r * 0.35, top: cy - r * 0.35, width: r * 0.7, height: r * 0.7, borderRadius: "50%",
            background: "radial-gradient(circle, rgba(255,255,255,0.95), rgba(255,255,255,0) 70%)" }} />
        </AbsoluteFill>
      );
    }
    case "stars":
      return (
        <AbsoluteFill>
          {Array.from({ length: 90 }, (_, i) => <div key={i} style={{ position: "absolute", left: ((i * 211) % 997) / 997 * W, top: ((i * 389) % 983) / 983 * H,
            width: (1 + (i % 3)) * u * 2, height: (1 + (i % 3)) * u * 2, borderRadius: "50%", background: "white",
            opacity: 0.3 + 0.6 * Math.abs(Math.sin((f + i * 13) / 22)) }} />)}
        </AbsoluteFill>
      );
    case "dawn": { // storm kit (signature 6): the sky warms from storm-dark to sunrise over ~3 s, sun glow rising at the horizon
      const k = Math.min(1, f / 90);
      return (
        <AbsoluteFill style={{ mixBlendMode: "screen", pointerEvents: "none" }}>
          <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(255,170,90,${0.05 + 0.25 * k}) 0%, rgba(255,214,150,${0.1 + 0.35 * k}) 60%, rgba(255,240,200,${0.15 + 0.45 * k}) 100%)` }} />
          <div style={{ position: "absolute", left: cx - r, top: cy - r * (0.2 + 0.6 * k), width: r * 2, height: r * 2, borderRadius: "50%",
            background: "radial-gradient(circle, rgba(255,246,216,0.95) 0%, rgba(255,200,120,0.5) 35%, rgba(255,200,120,0) 70%)", opacity: k }} />
        </AbsoluteFill>
      );
    }
    case "rays": // god rays fanning down from the top
      return (
        <AbsoluteFill style={{ mixBlendMode: "screen", opacity: 0.55 + 0.1 * Math.sin(f / 40),
          background: `repeating-conic-gradient(from ${170 + Math.sin(f / 70) * 12 + f * 0.04}deg at ${x * 100}% -10%, rgba(255,246,216,0.55) 0deg 3deg, rgba(255,246,216,0) 3deg 9deg)`,
          maskImage: "linear-gradient(180deg, black 0%, transparent 85%)", WebkitMaskImage: "linear-gradient(180deg, black 0%, transparent 85%)",
          filter: `blur(${6 * u}px)` }} />
      );
    case "halo": // warm glow behind a character
      return <div style={{ position: "absolute", left: cx - r, top: cy - r, width: r * 2, height: r * 2, borderRadius: "50%",
        background: color === "red" ? "radial-gradient(circle, rgba(255,60,40,0.95) 0%, rgba(220,20,10,0.6) 35%, rgba(200,0,0,0) 70%)"
          : "radial-gradient(circle, rgba(255,240,200,0.95) 0%, rgba(255,215,140,0.55) 35%, rgba(255,200,120,0) 70%)",
        transform: `scale(${1 + 0.04 * Math.sin(f / 20)})`, mixBlendMode: "screen" }} />;
    case "portal": { // fiery glowing ring
      const s = 1 + 0.03 * Math.sin(f / 6);
      return (
        <div style={{ position: "absolute", left: cx - r * 0.42, top: cy - r * 0.5, width: r * 0.84, height: r, borderRadius: "50%",
          transform: `scale(${s}) rotate(${Math.sin(f / 30) * 3}deg)`,
          background: "radial-gradient(ellipse at center, rgba(120,20,0,0.9) 0%, rgba(200,50,10,0.85) 45%, rgba(255,140,30,0.95) 62%, rgba(255,200,80,0.0) 75%)",
          boxShadow: `0 0 ${40 * u}px ${12 * u}px rgba(255,120,20,0.8), inset 0 0 ${60 * u}px rgba(255,180,60,0.9)` }} />
      );
    }
    case "waves_back":
    case "waves_front":
    case "sea": { // layered cartoon waves that scroll sideways and bob (Ref 5 sea): back = behind the boat, front = covers its hull
      const storm = color === "storm";
      const bands = kind === "waves_front" ? [0.9, 1.0] : kind === "waves_back" ? [0.62, 0.72, 0.8] : [0.62, 0.72, 0.8, 0.9, 1.0];
      const top = y || 0.6; // where the sea starts (fraction of height)
      const pal = storm ? ["#24495A", "#2D5A6E", "#36687D", "#3F7389", "#4C8096"] : ["#3E7FA8", "#4A8DB6", "#5A9CC4", "#68AAD0", "#7DB9DC"];
      return (
        <svg width={W} height={H} style={{ position: "absolute" }}>
          {bands.map((d, i) => {
            const yb = H * (top + (1 - top) * ((d - 0.6) / 0.4) * 0.9);
            const amp = H * (storm ? 0.035 : 0.018) * (0.6 + d * 0.6), wl = W * (0.16 + 0.08 * (1 - d));
            const speed = (storm ? 2.4 : 1.1) * (0.5 + d) * (i % 2 ? -1 : 1); // alternate directions, nearer = faster
            const off = ((f * speed) % wl + wl) % wl, bob = Math.sin(f / (storm ? 9 : 22) + i) * amp * 0.35;
            let p = `M ${-wl + off} ${H}`;
            for (let x = -wl + off; x <= W + wl; x += wl / 2) {
              const c = (Math.round((x - off) / (wl / 2)) % 2) ? 1 : -1;
              p += ` Q ${x + wl / 4} ${yb + bob + c * amp} ${x + wl / 2} ${yb + bob}`;
            }
            p += ` L ${W + wl} ${H} Z`;
            const ci = Math.min(pal.length - 1, Math.round(((d - 0.6) / 0.4) * (pal.length - 1)));
            return <g key={i}><path d={p} fill={pal[ci]} stroke="#16323F" strokeWidth={4 * u} />
              <path d={p} fill="none" stroke="rgba(255,255,255,0.35)" strokeWidth={3 * u} transform={`translate(0 ${7 * u})`} /></g>;
          })}
        </svg>
      );
    }
    case "clouds": { // soft cartoon clouds drifting sideways, two speeds
      return (
        <AbsoluteFill>
          {Array.from({ length: 6 }, (_, i) => {
            const sp = (0.25 + (i % 3) * 0.15) * u, w0 = W * (0.18 + (i % 3) * 0.06);
            const x = ((W * (i * 0.21) + f * sp * (i % 2 ? 1 : 0.7)) % (W + w0)) - w0;
            // always in the sky (2026-12-05: a plan put feet_y 0.5 and white ovals covered the ground and the figures)
            const yy = H * (Math.min(0.22, y || 0.1) + (i % 3) * 0.05);
            const dark = color === "storm" || color === "night";
            return <div key={i} style={{ position: "absolute", left: x, top: yy, width: w0, height: w0 * 0.32, opacity: (dark ? 0.55 : 0.6) - (i % 3) * 0.12,
              filter: `blur(${(3 + (i % 3) * 2) * u}px)` }}>
              {[0, 0.22, 0.48, 0.7].map((cx, j) => <div key={j} style={{ position: "absolute", left: `${cx * 100}%`, bottom: 0, width: `${30 + (j % 2) * 14}%`,
                height: `${70 + (j % 2) * 30}%`, borderRadius: "50%", background: dark ? "#4A5560" : "#FFFFFF" }} />)}
            </div>;
          })}
        </AbsoluteFill>
      );
    }
    case "rain": {
      return (
        <svg width={W} height={H} style={{ position: "absolute", opacity: 0.55 }}>
          {Array.from({ length: 140 }, (_, i) => {
            const x0 = ((i * 137.5) % W), sp = 28 + (i % 7) * 4, len = 26 + (i % 5) * 8;
            const yy = ((i * 61 + f * sp) % (H + 100)) - 100;
            return <line key={i} x1={x0 - yy * 0.18} y1={yy} x2={x0 - (yy + len) * 0.18} y2={yy + len} stroke="#D6E6F0" strokeWidth={2 * u} />;
          })}
        </svg>
      );
    }
    case "lightning": { // a white flash every ~3 s with a bolt
      const ph = f % 95, on = ph < 5;
      return on ? <AbsoluteFill style={{ background: `rgba(255,255,255,${(5 - ph) * 0.12})` }}>
        <svg width={W} height={H}><path d={`M ${W * (x || 0.7)} 0 L ${W * ((x || 0.7) - 0.03)} ${H * 0.18} L ${W * ((x || 0.7) + 0.01)} ${H * 0.2} L ${W * ((x || 0.7) - 0.04)} ${H * 0.42}`}
          fill="none" stroke="white" strokeWidth={8 * u} strokeLinejoin="round" /></svg></AbsoluteFill> : null;
    }
    case "fire": { // a living fire at a point: 3 flame tongues flicker + warm glow pulses (altars, torches, the king's court)
      const cx = W * (x ?? 0.5), base = H * (y ?? 0.9), fh = H * (h || 0.22);
      const glow = 0.55 + 0.25 * Math.sin(f / 3.1) + 0.1 * Math.sin(f / 1.7);
      const tongue = (i: number, col: string, sc: number) => {
        const k = 1 + 0.18 * Math.sin(f / (2.2 + i * 0.7) + i * 2) + 0.08 * Math.sin(f / 1.3 + i);
        const sway = Math.sin(f / (4 + i) + i) * fh * 0.06;
        const w = fh * 0.62 * sc, hh = fh * sc * k;
        return <path key={i} d={`M ${cx - w / 2} ${base} C ${cx - w / 2} ${base - hh * 0.5}, ${cx + sway - w * 0.15} ${base - hh * 0.7}, ${cx + sway} ${base - hh}
          C ${cx + sway + w * 0.15} ${base - hh * 0.7}, ${cx + w / 2} ${base - hh * 0.5}, ${cx + w / 2} ${base} Z`} fill={col} />;
      };
      return (
        <svg width={W} height={H} style={{ position: "absolute" }}>
          <defs><radialGradient id="fxglow"><stop offset="0%" stopColor="#FFB347" stopOpacity={glow} /><stop offset="100%" stopColor="#FF6A00" stopOpacity={0} /></radialGradient></defs>
          <circle cx={cx} cy={base - fh * 0.4} r={fh * 1.4} fill="url(#fxglow)" />
          {[-0.32, 0.3, -0.14, 0.16, 0].map((dx, i) => <g key={`o${i}`} transform={`translate(${dx * fh} ${Math.abs(dx) * fh * 0.25})`}>{tongue(i + 3, "#D8361A", 0.75 - Math.abs(dx) * 0.6)}</g>)}
          {tongue(0, "#E8401C", 1.0)}{tongue(1, "#FF8A1E", 0.78)}{tongue(2, "#FFE07A", 0.5)}
          <ellipse cx={cx} cy={base} rx={fh * 0.55} ry={fh * 0.09} fill="#3A2416" />
        </svg>
      );
    }
    case "embers": { // sparks rising from a point and fading (fire, revolt, Hanukkah)
      const cx = W * (x ?? 0.5), base = H * (y ?? 0.95);
      return (
        <svg width={W} height={H} style={{ position: "absolute" }}>
          {Array.from({ length: 46 }, (_, i) => {
            const life = 70 + (i * 13) % 50, t = (f + i * 17) % life, k = t / life;
            const px = cx + Math.sin(i * 7.3 + t / 9) * W * 0.06 * (1 + k) + ((i * 37) % 120 - 60) * u;
            const py = base - k * H * (0.45 + (i % 5) * 0.06);
            return <circle key={i} cx={px} cy={py} r={(2 + (i % 3)) * u * (1 - k * 0.6)} fill={i % 3 ? "#FFB347" : "#FFE9A8"} opacity={(1 - k) * 0.9} />;
          })}
        </svg>
      );
    }
    case "smoke": { // soft puffs rising, widening and fading (incense, altar, burnt offering)
      const cx = W * (x ?? 0.5), base = H * (y ?? 0.8);
      return (
        <svg width={W} height={H} style={{ position: "absolute" }}>
          <defs><filter id="fxsmoke"><feGaussianBlur stdDeviation={14 * u} /></filter></defs>
          {Array.from({ length: 9 }, (_, i) => {
            const life = 150, t = (f + i * (life / 9)) % life, k = t / life;
            return <circle key={i} cx={cx + Math.sin(t / 22 + i) * W * 0.04 + k * W * 0.03} cy={base - k * H * 0.55} r={(26 + k * 90) * u}
              fill="#F2EDE6" opacity={0.7 * (1 - k)} filter="url(#fxsmoke)" />;
          })}
        </svg>
      );
    }
    case "motes": { // dust motes floating slowly in a light beam (study, temple, camp at dawn)
      return (
        <svg width={W} height={H} style={{ position: "absolute" }}>
          {Array.from({ length: 60 }, (_, i) => {
            const px = ((i * 211.7) % W) + Math.sin(f / 40 + i) * 30 * u, py = ((i * 97.3 + f * (0.25 + (i % 4) * 0.12)) % H);
            const tw = 0.35 + 0.35 * Math.sin(f / 12 + i * 1.7);
            return <circle key={i} cx={px} cy={H - py} r={(2.5 + (i % 3) * 1.5) * u} fill="#FFF4D6" opacity={tw} style={{ filter: `drop-shadow(0 0 ${4 * u}px #FFE9A8)` }} />;
          })}
        </svg>
      );
    }
    case "leaves": { // leaves drifting down and sideways, turning (gardens, streets, wind)
      return (
        <svg width={W} height={H} style={{ position: "absolute" }}>
          {Array.from({ length: 16 }, (_, i) => {
            const sp = 1.6 + (i % 4) * 0.5, yy = ((i * 173 + f * sp) % (H + 120)) - 60;
            const xx = ((i * 331) % W) + Math.sin((f + i * 20) / 18) * 60 * u - yy * 0.15, rot = (f * (2 + i % 3) + i * 40) % 360;
            return <ellipse key={i} cx={xx} cy={yy} rx={10 * u} ry={5 * u} transform={`rotate(${rot} ${xx} ${yy})`}
              fill={["#C9772E", "#E0A33A", "#8A9A3B", "#B5532A"][i % 4]} opacity={0.85} />;
          })}
        </svg>
      );
    }
    case "birds": { // a few birds flapping across the sky (wide worlds, open sky)
      return (
        <svg width={W} height={H} style={{ position: "absolute" }}>
          {Array.from({ length: 6 }, (_, i) => {
            const bx = ((f * (2.2 + i * 0.3) + i * 260) % (W + 200)) - 100, by = H * (0.14 + (i % 3) * 0.06) + Math.sin(f / 15 + i) * 8 * u;
            const wing = Math.sin(f / 3 + i) * 9 * u, s = (10 + (i % 3) * 3) * u;
            return <path key={i} d={`M ${bx - s} ${by - wing} Q ${bx - s / 2} ${by - s * 0.6} ${bx} ${by} Q ${bx + s / 2} ${by - s * 0.6} ${bx + s} ${by - wing}`}
              fill="none" stroke="#2A2A33" strokeWidth={2.4 * u} strokeLinecap="round" />;
          })}
        </svg>
      );
    }
    case "sparkle": { // twinkling four-point stars around a holy object (the plate, the sheet, the menorah)
      const cx = W * (x ?? 0.5), cy = H * (y ?? 0.6), r0 = H * (h || 0.25);
      return (
        <svg width={W} height={H} style={{ position: "absolute" }}>
          {Array.from({ length: 14 }, (_, i) => {
            const a = i * 2.39996, rr = r0 * (0.5 + (i % 5) * 0.13), px = cx + Math.cos(a + f / 90) * rr, py = cy + Math.sin(a + f / 90) * rr * 0.7;
            const k = Math.max(0, Math.sin(f / 7 + i * 1.3)), s = (6 + (i % 3) * 4) * u * k;
            return <path key={i} d={`M ${px} ${py - s} L ${px + s * 0.25} ${py - s * 0.25} L ${px + s} ${py} L ${px + s * 0.25} ${py + s * 0.25} L ${px} ${py + s}
              L ${px - s * 0.25} ${py + s * 0.25} L ${px - s} ${py} L ${px - s * 0.25} ${py - s * 0.25} Z`} fill="#FFF6C8" opacity={0.95 * k} />;
          })}
        </svg>
      );
    }
    case "light_sweep": { // a bright diagonal streak sweeps across every ~4 s (reveals, verses, the answer)
      const ph = (f % 120) / 120, px = -0.4 + ph * 1.8;
      return <AbsoluteFill style={{ background: `linear-gradient(105deg, transparent ${(px - 0.12) * 100}%, rgba(255,250,230,0.38) ${px * 100}%, transparent ${(px + 0.12) * 100}%)`,
        pointerEvents: "none" }} />;
    }
    case "fg_grass": case "fg_rocks": { // a dark blurred foreground band sliding faster than the camera (2.5-D parallax depth)
      const off = (f * 1.8) % W, top = H * (y ?? 0.9);
      const blade = (i: number, ox: number) => {
        const bx = ((i * 53) % W) - off + ox, hh = (kind === "fg_grass" ? 70 + (i * 29) % 80 : 40 + (i * 23) % 60) * u;
        return kind === "fg_grass"
          ? <path key={`${ox}-${i}`} d={`M ${bx} ${H} Q ${bx + 6 * u} ${H - hh * 0.6} ${bx + 14 * u * Math.sin(f / 20 + i)} ${H - hh} Q ${bx + 10 * u} ${H - hh * 0.5} ${bx + 16 * u} ${H} Z`} fill="#1E2419" />
          : <ellipse key={`${ox}-${i}`} cx={bx} cy={H} rx={(50 + (i * 17) % 60) * u} ry={hh} fill="#1D1A17" />;
      };
      return (
        <svg width={W} height={H} style={{ position: "absolute", filter: `blur(${6 * u}px)`, opacity: 0.9 }}>
          <rect x={0} y={top + 30 * u} width={W} height={H - top} fill={kind === "fg_grass" ? "#1E2419" : "#1D1A17"} />
          {Array.from({ length: kind === "fg_grass" ? 70 : 18 }, (_, i) => blade(i, 0))}
          {Array.from({ length: kind === "fg_grass" ? 70 : 18 }, (_, i) => blade(i, W))}
        </svg>
      );
    }
    case "candle": { // a warm candle-light glow that breathes and flickers (night rooms, kitchens, the menorah)
      const cx = W * (x ?? 0.5), cy = H * (y ?? 0.6), k = 0.6 + 0.2 * Math.sin(f / 2.3) + 0.12 * Math.sin(f / 0.9 + 1);
      return <AbsoluteFill style={{ background: `radial-gradient(circle at ${cx}px ${cy}px, rgba(255,170,70,${0.55 * k}) 0%, rgba(255,140,40,${0.22 * k}) ${H * (h || 0.35)}px, transparent ${H * (h || 0.35) * 2}px)`,
        pointerEvents: "none" }} />;
    }
    case "ripples": { // rings spreading on water around a point
      return (
        <svg width={W} height={H} style={{ position: "absolute" }}>
          {[0, 1, 2].map((i) => {
            const k = ((f + i * 20) % 60) / 60;
            return <ellipse key={i} cx={x * W} cy={y * H} rx={W * (0.04 + k * 0.12)} ry={H * (0.01 + k * 0.03)} fill="none"
              stroke="white" strokeWidth={3 * u} opacity={(1 - k) * 0.7} />;
          })}
        </svg>
      );
    }
    case "endscreen": { // two video slots + subscribe circle (the reference's last ~20 s)
      const box: React.CSSProperties = { position: "absolute", border: `${5 * u}px solid rgba(255,255,255,0.9)`, borderRadius: 20 * u,
        boxShadow: `0 ${8 * u}px ${30 * u}px rgba(0,0,0,0.35)` };
      const lab: React.CSSProperties = { position: "absolute", color: "white", fontFamily: "sans-serif", fontWeight: 800, fontSize: 44 * u,
        textShadow: "0 3px 6px rgba(0,0,0,0.6)", textAlign: "center", width: 520 * u };
      return (
        <AbsoluteFill>
          <div style={{ ...box, left: 0.12 * W, top: 0.36 * H, width: 0.32 * W, height: 0.18 * W }} />
          <div style={{ ...lab, left: 0.12 * W + (0.32 * W - 520 * u) / 2, top: 0.36 * H - 70 * u }}>Continue the Journey</div>
          <div style={{ ...box, left: 0.64 * W, top: 0.38 * H, width: 0.16 * W, height: 0.16 * W, borderRadius: "50%" }} />
          <div style={{ ...lab, left: 0.72 * W - 260 * u, top: 0.38 * H - 70 * u }}>Subscribe</div>
        </AbsoluteFill>
      );
    }
    default:
      return null;
  }
};

export const Builtin: React.FC<{ kind: string; f: number; W: number; H: number }> = ({ kind, f, W, H }) => {
  const u = H / 1080;
  switch (kind) {
    case "grid":
      return (
        <AbsoluteFill style={{ background: "#F4F3EE",
          backgroundImage: `linear-gradient(rgba(35,31,32,0.085) ${1.5 * u}px, transparent ${1.5 * u}px), linear-gradient(90deg, rgba(35,31,32,0.085) ${1.5 * u}px, transparent ${1.5 * u}px)`,
          backgroundSize: `${48 * u}px ${48 * u}px` }}>
          <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 42%, rgba(255,255,255,0.6), rgba(230,226,216,0.22) 75%)" }} />
        </AbsoluteFill>
      );
    case "bible_page": {
      // rows of faint grey "print" lines in two columns, like a printed Bible page behind the verse
      const rows = Array.from({ length: 34 }, (_, i) => i);
      return (
        <AbsoluteFill style={{ background: "linear-gradient(180deg, #E4E0D8, #D3CEC4)" }}>
          {[0.08, 0.53].map((x0, c) => rows.map((r) => (
            <div key={`${c}-${r}`} style={{ position: "absolute", left: (x0 + (r % 5 === 0 ? 0.02 : 0)) * W, top: (0.06 + r * 0.026) * H,
              width: (0.39 - (r % 7 === 3 ? 0.12 : 0) - (r % 5 === 0 ? 0.02 : 0)) * W, height: 6 * u, borderRadius: 3 * u,
              background: "rgba(60,55,50,0.22)", filter: `blur(${1.2 * u}px)` }} />
          )))}
          <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 50%, rgba(255,255,255,0.35), rgba(0,0,0,0.18) 85%)" }} />
        </AbsoluteFill>
      );
    }
    case "desk":
      return (
        <AbsoluteFill style={{ background: "#5A3A22",
          backgroundImage: `repeating-linear-gradient(90deg, rgba(0,0,0,0.0) 0, rgba(0,0,0,0.0) ${90 * u}px, rgba(0,0,0,0.12) ${92 * u}px, rgba(0,0,0,0.0) ${94 * u}px), repeating-linear-gradient(0deg, rgba(255,255,255,0.03) 0, rgba(255,255,255,0.03) ${3 * u}px, transparent ${3 * u}px, transparent ${9 * u}px)` }}>
          <AbsoluteFill style={{ background: "radial-gradient(circle at 45% 35%, rgba(255,210,150,0.35), rgba(0,0,0,0.45) 80%)" }} />
        </AbsoluteFill>
      );
    case "library": { // bright warm editorial study room (sunlit window + framed shelves + reading desk, matches R04 depth)
      const book = (x: number, y: number, w: number, h: number, c: string, k: number) => (
        <div key={k} style={{ position: "absolute", left: x * W, top: y * H, width: w * W, height: h * H, background: c,
          border: `${3 * u}px solid #231F20`, borderRadius: 5 * u, boxShadow: `inset 0 -${4 * u}px 0 rgba(0,0,0,0.12)` }} />);
      const shelfSide = (xBase: number, keyPfx: string) =>
        Array.from({ length: 3 }, (_, r) => Array.from({ length: 6 }, (_, c) => (
          <div key={`${keyPfx}-${r}-${c}`} style={{ position: "absolute", left: (xBase + c * 0.031) * W, top: (0.08 + r * 0.19) * H, width: 0.025 * W,
            height: (0.14 - (c % 3) * 0.018) * H, marginTop: ((c % 3) * 0.018) * H,
            background: ["#9E4E3B", "#2F6F6D", "#C89538", "#4D6478", "#B4653E", "#6F8A6E"][(c + r) % 6],
            border: `${2 * u}px solid #231F20`, borderRadius: 2 * u }} />)));
      return (
        <AbsoluteFill style={{ background: "linear-gradient(180deg, #F5EFE4 0%, #E7DCCB 76%, #CDBBA3 76%, #BFA98E 100%)" }}>
          {/* backlit sunlit window centre */}
          <div style={{ position: "absolute", left: 0.30 * W, top: 0.07 * H, width: 0.40 * W, height: 0.48 * H,
            background: "linear-gradient(180deg, #FFFDF7 0%, #EBF5FA 100%)", border: `${8 * u}px solid #CBB9A0`,
            borderRadius: 6 * u, boxShadow: `0 0 ${45 * u}px rgba(255,250,232,0.75)` }}>
            <div style={{ position: "absolute", left: "49%", top: 0, bottom: 0, width: 6 * u, background: "#CBB9A0" }} />
            <div style={{ position: "absolute", top: "48%", left: 0, right: 0, height: 6 * u, background: "#CBB9A0" }} />
          </div>
          {/* left & right bookcase wings */}
          <div style={{ position: "absolute", left: 0.015 * W, top: 0.04 * H, width: 0.21 * W, height: 0.66 * H,
            background: "#D8C6AE", border: `${4 * u}px solid #231F20`, borderRadius: 6 * u }} />
          <div style={{ position: "absolute", right: 0.015 * W, top: 0.04 * H, width: 0.21 * W, height: 0.66 * H,
            background: "#D8C6AE", border: `${4 * u}px solid #231F20`, borderRadius: 6 * u }} />
          {shelfSide(0.028, "L")}
          {shelfSide(0.785, "R")}
          {Array.from({ length: 3 }, (_, r) => (
            <React.Fragment key={r}>
              <div style={{ position: "absolute", left: 0.015 * W, width: 0.21 * W, top: (0.22 + r * 0.19) * H, height: 10 * u, background: "#9E8264", borderTop: `${2 * u}px solid #231F20` }} />
              <div style={{ position: "absolute", right: 0.015 * W, width: 0.21 * W, top: (0.22 + r * 0.19) * H, height: 10 * u, background: "#9E8264", borderTop: `${2 * u}px solid #231F20` }} />
            </React.Fragment>
          ))}
          {Array.from({ length: 3 }, (_, i) => book(0.03 + (i % 2) * 0.012, 0.72 + i * 0.055, 0.18, 0.045, i % 2 ? "#F2ECE0" : "#DED5C5", i))}
          <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 42%, rgba(255,252,240,0.22) 35%, rgba(60,40,20,0.18) 100%)" }} />
        </AbsoluteFill>
      );
    }
    case "speedlines": {
      // the reference's "travel" / time-jump background: cyan radial speed lines rushing out from the centre
      return (
        <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 50%, #FFFFFF 0%, #DFF7FB 18%, #7FD6E6 60%, #3BB3CB 100%)" }}>
          <AbsoluteFill style={{ background: `repeating-conic-gradient(from ${f * 3}deg at 50% 50%, rgba(255,255,255,0.75) 0deg 1.2deg, rgba(255,255,255,0) 1.2deg 7deg)`,
            maskImage: "radial-gradient(circle at 50% 50%, transparent 12%, black 40%)", WebkitMaskImage: "radial-gradient(circle at 50% 50%, transparent 12%, black 40%)" }} />
        </AbsoluteFill>
      );
    }
    case "night":
      return <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 30%, #23305A, #0B1020 70%)" }} />;
    case "glory":
      return (
        <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 40%, #FFFBEA, #F3DFA6 45%, #B89A55 100%)" }}>
          <AbsoluteFill style={{ background: `repeating-conic-gradient(from 0deg at 50% 40%, rgba(255,255,255,0.22) 0deg 6deg, rgba(255,255,255,0) 6deg 18deg)` }} />
        </AbsoluteFill>
      );
    default:
      return <AbsoluteFill style={{ background: "#333" }} />;
  }
};
