// Scene player for the matched flat style (2026-12-23). A video = one JSON of scenes; all times in seconds from the scene start.
import React from "react";
import { AbsoluteFill, Audio, Easing, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Montserrat";
const FONT = loadFont("normal", { weights: ["600", "800", "900"], subsets: ["latin"] }).fontFamily;
const C = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };
const io = Easing.inOut(Easing.cubic), out = Easing.out(Easing.cubic), back = Easing.out(Easing.back(1.5));
const mix = (t: number, a: number, b: number, x = 0, y = 1, e = io) => (b <= a ? (t >= b ? y : x) : interpolate(t, [a, b], [x, y], { ...C, easing: e }));
type KF = { t: number; x?: number; y?: number; h?: number; op?: number; rot?: number; blur?: number; bright?: number };
export type Layer = { img: string; ar: number; x: number; y: number; h: number; enter?: string; at?: number; out?: number; flip?: boolean; idle?: string; kf?: KF[]; blur?: number; bright?: number; depth?: number; shadow?: boolean; op?: number };
export type Txt = { k: "key" | "box" | "red" | "tag" | "bubble" | "quiet"; text: string; x: number; y: number; s: number; at: number; end?: number; rot?: number; behind?: boolean; typed?: boolean };
export type Scene = { d: number; bg?: string; color?: string; bgBlur?: number; bgBright?: number[]; cam?: { z?: number[]; x?: number[]; y?: number[]; e?: string }; layers?: Layer[]; texts?: Txt[]; fx?: any[]; verse?: any; calendar?: any; trans?: string; sub?: [number, number, string][] };

const at = (l: Layer, t: number, key: keyof KF, base: number) => {
  let v = base, pt = 0;
  for (const k of l.kf || []) if (k[key] !== undefined) { const st = k.t; v = t <= st ? v : mix(t, st, st + 0.7, v, k[key] as number); pt = st; }
  return v;
};
const Fig: React.FC<{ l: Layer; t: number; cam: any }> = ({ l, t, cam }) => {
  const a = l.at || 0, u = t - a, e = l.enter || "cut";
  if (u < 0 || (l.out !== undefined && t > l.out + 0.3)) return null;
  const p = e === "cut" ? 1 : mix(u, 0, e === "drop" ? 0.42 : 0.5, 0, 1, e === "pop" ? back : out), q = 1 - p;
  let dx = 0, dy = 0, sc = 1, op = l.op ?? 1, bl = l.blur || 0;
  if (e === "left") dx = -1500 * q; if (e === "right") dx = 1500 * q; if (e === "up") dy = 900 * q; if (e === "drop") dy = -900 * q; if (e === "pop") sc = 0.4 + 0.6 * p;
  if (e === "fade" || e === "pop") op *= Math.min(1, p * 1.4); if (["left", "right", "up", "drop"].includes(e)) bl += 16 * q;
  if (l.out !== undefined) op *= mix(t, l.out, l.out + 0.3, 1, 0);
  const s = random(l.img + l.x) * 6, h = at(l, t, "h", l.h), x = at(l, t, "x", l.x), y = at(l, t, "y", l.y);
  let r = at(l, t, "rot", 0), sy = 1, sx = 1;
  const id = l.idle || "breathe";
  if (id === "breathe") { sy = 1 + 0.012 * Math.sin(t * 2.2 + s); r += 0.5 * Math.sin(t * 1.1 + s); }
  if (id === "menace") { sy = 1 + 0.02 * Math.sin(t * 1.7 + s); r += 1.3 * Math.sin(t * 0.9 + s); dx += 8 * Math.sin(t * 1.3); }
  if (id === "float") dy += 12 * Math.sin(t * 1.6 + s);
  if (id === "puppet") { r += 5 * Math.sin(t * 3 + s); dy += 14 * Math.abs(Math.sin(t * 3 + s)); }
  if (id === "shiver") dx += 3 * Math.sin(t * 41 + s);
  const w = h * l.ar, br = at(l, t, "bright", l.bright ?? 1), dp = l.depth ?? 1, px = (cam.x * (dp - 1)), blr = at(l, t, "blur", bl) + (l.kf?.some((k) => k.blur !== undefined) ? 0 : 0);
  return (
    <>
      {l.shadow !== false && !l.blur && <div style={{ position: "absolute", left: x + dx + px - w * 0.42, top: y - h * 0.018, width: w * 0.84, height: h * 0.045, borderRadius: "50%", background: "#000", opacity: 0.3 * op, filter: "blur(4px)" }} />}
      <Img src={staticFile(l.img)} style={{ position: "absolute", left: x + dx + px - w / 2, top: y + dy - h, width: w, height: h, opacity: op, transformOrigin: "50% 100%", transform: `rotate(${r}deg) scale(${(l.flip ? -1 : 1) * sc * sx},${sc * sy})`, filter: `${blr > 0.4 ? `blur(${blr}px) ` : ""}${br !== 1 ? `brightness(${br})` : ""}` || undefined }} />
    </>
  );
};
const Word: React.FC<{ x: Txt; t: number }> = ({ x, t }) => {
  const u = t - x.at; if (u < 0 || (x.end !== undefined && t > x.end)) return null;
  const p = mix(u, 0, 0.26, 0, 1, back), op = Math.min(1, u / 0.1) * (x.end !== undefined ? mix(t, x.end - 0.18, x.end, 1, 0) : 1), str = x.typed ? x.text.slice(0, Math.ceil(u * 26)) : x.text;
  const base: React.CSSProperties = { position: "absolute", left: x.x, top: x.y, whiteSpace: "nowrap", fontFamily: FONT, fontWeight: 900, fontSize: x.s, lineHeight: 1, opacity: op, transform: `translate(-50%,-50%) rotate(${x.rot || 0}deg) scale(${0.6 + 0.4 * p + 0.012 * u})` };
  if (x.k === "box") return <div style={{ ...base, color: "#fff", background: "#1b191a", padding: `${x.s * 0.22}px ${x.s * 0.38}px`, boxShadow: "7px 9px 0 rgba(0,0,0,.35)" }}>{str}</div>;
  if (x.k === "tag") return <div style={{ ...base, left: 26, top: 40, transform: "none", fontWeight: 800, color: "#fff", background: "#1b191a", padding: "9px 18px", borderRadius: 8 }}>{str}</div>;
  if (x.k === "quiet") return <div style={{ ...base, color: "#fff", fontWeight: 800, textShadow: "0 4px 0 #14100c,0 0 18px rgba(0,0,0,.6)" }}>{str}</div>;
  if (x.k === "bubble") return <div style={{ ...base, color: "#1b191a", background: "#fff", border: "6px solid #1b191a", borderRadius: 40, padding: "20px 34px", fontWeight: 800 }}>{str}<div style={{ position: "absolute", left: 60, bottom: -30, width: 0, height: 0, borderLeft: "10px solid transparent", borderRight: "34px solid transparent", borderTop: "30px solid #1b191a" }} /></div>;
  const g = x.k === "red" ? ["#ff3b2e", "#c4150f"] : ["#ffb833", "#f48a12"], w = x.s * 0.15;
  return (
    <div style={base}><span style={{ position: "absolute", left: x.s * 0.04, top: x.s * 0.07, color: "#14100c", WebkitTextStroke: `${w * 1.5}px #14100c` }}>{str}</span>
      <span style={{ position: "absolute", left: 0, top: 0, color: "#14100c", WebkitTextStroke: `${w}px #14100c` }}>{str}</span>
      <span style={{ position: "relative", background: `linear-gradient(180deg,${g[0]} 20%,${g[1]} 85%)`, WebkitBackgroundClip: "text", color: "transparent" }}>{str}</span></div>
  );
};
const Fx: React.FC<{ f: any; t: number }> = ({ f, t }) => {
  const o = mix(t, f.at || 0, (f.at || 0) + (f.dur || 0.6)) * (f.end ? mix(t, f.end, f.end + 0.5, 1, 0) : 1);
  if (f.k === "glow") { const k = 1 + 0.05 * Math.sin(t * 9) + 0.03 * Math.sin(t * 21); return <div style={{ position: "absolute", left: f.x - f.r * k, top: f.y - f.r * k * 0.8, width: 2 * f.r * k, height: 1.6 * f.r * k, borderRadius: "50%", background: `radial-gradient(closest-side,${f.c || "rgba(255,214,120,.9)"},rgba(255,170,60,.35) 50%,transparent)`, opacity: o * (f.op ?? 1) }} />; }
  if (f.k === "dark") return <div style={{ position: "absolute", inset: -900, background: f.c || "#0a0d24", opacity: o * (f.op ?? 0.7) }} />;
  if (f.k === "motes") return <>{Array.from({ length: f.n || 40 }, (_, i) => { const r = (k: string) => random(k + i + (f.seed || "")), l = (r("l") + t * 0.1) % 1; return <div key={i} style={{ position: "absolute", left: r("x") * 1920 + 40 * Math.sin(t + i), top: 1100 - l * 1200, width: 3 + 7 * r("s"), height: 3 + 7 * r("s"), borderRadius: 9, background: f.c || "#ffd98a", opacity: o * Math.sin(l * Math.PI) * 0.85 }} />; })}</>;
  if (f.k === "stars") return <>{Array.from({ length: 120 }, (_, i) => <div key={i} style={{ position: "absolute", left: random("a" + i) * 2300 - 190 - t * 5, top: random("b" + i) * 1200 - 60, width: 2 + 3 * random("c" + i), height: 2 + 3 * random("c" + i), borderRadius: 5, background: "#fff", opacity: 0.25 + 0.6 * Math.abs(Math.sin(t * 0.8 + i)) }} />)}</>;
  if (f.k === "rays") return <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0, opacity: o * (f.op ?? 0.3) }}>{Array.from({ length: 20 }, (_, i) => <path key={i} transform={`rotate(${i * 18 + t * 6} ${f.x} ${f.y})`} d={`M${f.x},${f.y} l-90,-2000 h180Z`} fill={f.c || "#fff3c8"} />)}</svg>;
  if (f.k === "earth") return <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0, overflow: "visible" }}><defs><clipPath id="e"><circle cx={f.x} cy={f.y} r={f.r} /></clipPath></defs><circle cx={f.x} cy={f.y} r={f.r} fill="#1f4f74" stroke="#0b0d14" strokeWidth={12} /><g clipPath="url(#e)"><g transform={`translate(${-((t * 40) % 900)},0)`}>{[0, 900, 1800].map((q) => <g key={q} fill="#56a350" transform={`translate(${q},0)`}><path d={`M${f.x - 700},${f.y - 330} q120,-90 230,-20 q90,90 20,210 q-60,150 -150,90 q-110,-120 -100,-280Z`} /><path d={`M${f.x - 330},${f.y - 420} q190,-70 300,40 q60,140 -70,190 q-140,40 -220,-60Z`} /><path d={`M${f.x - 270},${f.y - 60} q160,-60 230,60 q10,180 -110,230 q-120,-90 -120,-290Z`} /></g>)}</g><circle cx={f.x + f.r * 0.35} cy={f.y + f.r * 0.1} r={f.r * 1.05} fill="none" stroke="#000" strokeWidth={f.r * 0.5} opacity={0.22} /></g></svg>;
  if (f.k === "strings") return <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>{f.to.map((q: number[], i: number) => <path key={i} d={`M${q[0]},${q[1]} Q${(q[0] + q[2]) / 2 + 14 * Math.sin(t * 3 + i)},${(q[1] + q[3]) / 2 + 40} ${q[2]},${q[3] - 14 * Math.abs(Math.sin(t * 3))}`} stroke="#14100c" strokeWidth={5} fill="none" opacity={o} />)}</svg>;
  if (f.k === "eyes") { const op = mix(t, f.at, f.at + 0.25), bk = (t - f.at) % 2.7 > 2.55 ? 0.1 : 1; return <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>{[-1, 1].map((d) => <g key={d} transform={`translate(${f.x + d * f.s},${f.y}) scale(${d * f.s / 60},${(op * bk * f.s) / 60})`}><ellipse rx={60} ry={34} fill="#ff2b1a" opacity={0.5} style={{ filter: "blur(16px)" }} /><path d="M-42,14 C-10,22 30,8 46,-24 C10,-20 -24,-10 -42,14Z" fill="#fff" stroke="#ff4a33" strokeWidth={5} /></g>)}</svg>; }
  return null;
};
const Verse: React.FC<{ v: any; t: number }> = ({ v, t }) => {
  const words = v.text.split(" "), rows: string[][] = [[]]; words.forEach((w: string) => { if ([...rows[rows.length - 1], w].join(" ").length > (v.cols || 40)) rows.push([]); rows[rows.length - 1].push(w); });
  let n = 0; const hl = v.hl, start = v.at || 0.4, per = v.dur / words.length;
  return (
    <div style={{ position: "absolute", left: v.x ?? 960, top: v.y ?? 400, transform: "translate(-50%,-50%)", textAlign: "center", fontFamily: FONT, color: "#1b191a" }}>
      <div style={{ fontWeight: 900, fontSize: 72, borderBottom: "8px solid #1b191a", display: "inline-block", padding: "0 14px 6px", marginBottom: 34 }}>{v.ref}</div>
      {rows.map((r, i) => <div key={i} style={{ fontWeight: 600, fontSize: v.s || 54, lineHeight: 1.42, whiteSpace: "nowrap" }}>{r.map((w) => { const k = n++, s = start + k * per, on = k >= hl[0] && k <= hl[1]; return <span key={k} style={{ opacity: mix(t, s, s + 0.2, 0.12, 1), fontWeight: on ? 800 : 600, padding: "0 .13em", background: on ? `linear-gradient(90deg,#ffe22e ${mix(t, s, s + 0.25, 0, 100)}%,transparent 0)` : undefined }}>{w}</span>; })}</div>)}
    </div>
  );
};
export type Video = { fps: number; scenes: Scene[]; audio?: string; logo?: string };
const One: React.FC<{ s: Scene; t: number }> = ({ s, t }) => {
  const c = s.cam || {}, e = c.e === "lin" ? Easing.linear : io, g = (a: number[] | undefined, d: number) => (a ? mix(t, 0, s.d, a[0], a[1] ?? a[0], e) : d);
  const z = g(c.z, 1), cam = { x: g(c.x, 0), y: g(c.y, 0) }, bb = s.bgBright ? mix(t, s.bgBright[2] ?? 0, (s.bgBright[2] ?? 0) + 0.5, s.bgBright[0], s.bgBright[1]) : 1;
  const T = (b: boolean) => (s.texts || []).filter((x) => !!x.behind === b).map((x, i) => <Word key={i} x={x} t={t} />);
  return (
    <AbsoluteFill style={{ background: s.color || "#0a0c18", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${z}) translate(${cam.x}px,${cam.y}px)` }}>
        {s.bg && <Img src={staticFile(s.bg)} style={{ position: "absolute", left: -60 - cam.x * 0.35, top: -34 - cam.y * 0.35, width: 2040, height: 1148, objectFit: "cover", filter: `blur(${s.bgBlur ?? 3}px) brightness(${bb})` }} />}
        {(s.fx || []).filter((f) => !f.front).map((f, i) => <Fx key={i} f={f} t={t} />)}
        {T(true)}
        {(s.layers || []).map((l, i) => <Fig key={i} l={l} t={t} cam={cam} />)}
        {(s.fx || []).filter((f) => f.front === "in").map((f, i) => <Fx key={i} f={f} t={t} />)}
      </AbsoluteFill>
      {(s.fx || []).filter((f) => f.front === true).map((f, i) => <Fx key={i} f={f} t={t} />)}
      {s.verse && <Verse v={s.verse} t={t} />}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center,transparent 58%,rgba(0,0,0,.5) 115%)" }} />
      {T(false)}
      {(s.sub || []).map(([a, b, x], i) => t >= a && t < b && <div key={i} style={{ position: "absolute", left: 0, right: 0, bottom: 22, textAlign: "center" }}><span style={{ fontFamily: FONT, fontWeight: 600, fontSize: 32, color: "#fff", background: "rgba(0,0,0,.62)", padding: "7px 18px", borderRadius: 8 }}>{x}</span></div>)}
    </AbsoluteFill>
  );
};
export const Flat: React.FC<{ video: Video }> = ({ video }) => {
  const f = useCurrentFrame(), { fps } = useVideoConfig(), T = f / fps; let a = 0, i = 0;
  while (i < video.scenes.length - 1 && T >= a + video.scenes[i].d - 1e-6) a += video.scenes[i++].d;
  const s = video.scenes[i], t = T - a, tr = s.trans || "cut";
  const prev = i > 0 && (tr === "fade" || tr === "slide") && t < 0.45 ? video.scenes[i - 1] : null, p = mix(t, 0, 0.45);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {prev && <One s={prev} t={prev.d + t} />}
      <AbsoluteFill style={{ opacity: tr === "fade" ? p : 1, transform: tr === "slide" && t < 0.45 ? `translateX(${1920 * (1 - p)}px)` : undefined, filter: tr === "blur" && t < 0.35 ? `blur(${26 * (1 - t / 0.35)}px)` : undefined }}><One s={s} t={t} /></AbsoluteFill>
      {tr === "flash" && <AbsoluteFill style={{ background: "#fff", opacity: mix(t, 0, 0.3, 0.95, 0) }} />}
      {tr === "black" && <AbsoluteFill style={{ background: "#000", opacity: mix(t, 0, 0.4, 1, 0) }} />}
      {video.logo && <Img src={staticFile(video.logo)} style={{ position: "absolute", right: 30, top: 26, width: 270, opacity: 0.65 }} />}
      {video.audio && <Audio src={staticFile(video.audio)} />}
    </AbsoluteFill>
  );
};
