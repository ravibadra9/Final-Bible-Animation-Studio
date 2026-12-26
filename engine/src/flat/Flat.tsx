// Scene player for the matched flat style (2026-12-23). A video = one JSON of scenes; all times in seconds from the scene start.
import React from "react";
import { AbsoluteFill, Audio, Easing, Img, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Montserrat";
import { KitText, KitDev, KITTXT, KITDEV, VP, Stage, Svg as KSvg } from "./Kit";
import { DEV8 } from "./Kit8";
import { Kit2Text, Kit2Dev, KIT2TXT, KIT2DEV } from "./Kit2";
import { Kit3Text, Kit3Dev, KIT3TXT, KIT3DEV } from "./Kit3";
import { SigDev, SIGDEV, SHARDS } from "./Kit4";
import { CineDev, CINEDEV } from "./Cine";
import { DEV5 } from "./Kit5";
import { DEV6 } from "./Kit6";
import { DEV7 } from "./Kit7";
const OUR: any = { ...DEV5, ...DEV6, ...DEV7, ...DEV8 };
const OurDev: React.FC<{ d: any; t: number }> = ({ d, t }) => { const e = d.end !== undefined ? mix(t, d.end - 0.25, d.end, 1, 0) : 1; return e > 0 && t >= (d.at || 0) - 0.001 ? <div style={{ position: "absolute", inset: 0, opacity: e * (d.at ? mix(t, d.at, d.at + 0.2) : 1) }}>{OUR[d.k](d, t)}</div> : null; };
const FONT = loadFont("normal", { weights: ["600", "800", "900"], subsets: ["latin"] }).fontFamily;
const C = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };
const io = Easing.inOut(Easing.cubic), out = Easing.out(Easing.cubic), back = Easing.out(Easing.back(1.5));
const mix = (t: number, a: number, b: number, x = 0, y = 1, e = io) => (b <= a ? (t >= b ? y : x) : interpolate(t, [a, b], [x, y], { ...C, easing: e }));
type KF = { t: number; x?: number; y?: number; h?: number; op?: number; rot?: number; blur?: number; bright?: number };
export type Layer = { img: string; ar: number; x: number; y: number; h: number; enter?: string; at?: number; out?: number; flip?: boolean; idle?: string; kf?: KF[]; blur?: number; bright?: number; depth?: number; shadow?: boolean; op?: number; cloth?: number; sil?: boolean; tint?: string; pivot?: string; go?: [number, number]; clip?: [number, number]; top?: boolean };
export type Txt = { k: string; text: string; x: number; y: number; s: number; at: number; end?: number; rot?: number; behind?: boolean; typed?: boolean };
export type Scene = { d: number; bg?: string; color?: string; bgBlur?: number; bgBright?: number[]; cam?: { z?: number[]; x?: number[]; y?: number[]; e?: string; k?: any[] }; freeze?: number; layers?: Layer[]; texts?: Txt[]; fx?: any[]; verse?: any; calendar?: any; dev?: any[]; panels?: any[]; shake?: number[]; bw?: number; trans?: string; sub?: [number, number, string][] };

const at = (l: Layer, t: number, key: keyof KF, base: number) => {
  let v = base, pt = 0;
  for (const k of l.kf || []) if (k[key] !== undefined) { const st = k.t; v = t <= st ? v : mix(t, st, st + 0.7, v, k[key] as number); pt = st; }
  return v;
};
const Fig: React.FC<{ l: Layer; t: number; cam: any }> = ({ l, t, cam }) => {
  const a = l.at || 0, u = t - a, e = l.enter || "cut";
  if (u < 0 || (l.out !== undefined && t > l.out + 0.3)) return null;
  const p = e === "cut" ? 1 : mix(u, 0, e === "drop" ? 0.42 : 0.5, 0, 1, e === "pop" ? back : out), q = 1 - p;
  let dx = 0, dy = 0, sc = 1, op = (l.op ?? 1), bl = l.blur || 0;
  if (e === "left") dx = -1500 * q; if (e === "right") dx = 1500 * q; if (e === "up") dy = 900 * q; if (e === "drop") dy = -900 * q; if (e === "pop") sc = 0.4 + 0.6 * p;
  if (e === "fade" || e === "pop") op *= Math.min(1, p * 1.4); if (["left", "right", "up", "drop"].includes(e)) bl += 16 * q;
  if (l.out !== undefined) op *= mix(t, l.out, l.out + 0.3, 1, 0);
  op = at(l, t, "op", op); const s = random(l.img + l.x) * 6, h = at(l, t, "h", l.h), x = at(l, t, "x", l.x), y = at(l, t, "y", l.y);
  let r = at(l, t, "rot", 0), sy = 1, sx = 1;
  const id = l.idle || "breathe";
  if (id === "breathe") { sy = 1 + 0.026 * Math.sin(t * 2.6 + s); r += 1.9 * Math.sin(t * 1.7 + s); dx += 7 * Math.sin(t * 1.2 + s); dy += 5 * Math.sin(t * 2.6 + s); }
  if (id === "menace") { sy = 1 + 0.028 * Math.sin(t * 2 + s); r += 2 * Math.sin(t * 1.2 + s); dx += 15 * Math.sin(t * 1.5); }
  if (id === "float") dy += 12 * Math.sin(t * 1.6 + s);
  if (id === "puppet") { r += 5 * Math.sin(t * 3 + s); dy += 14 * Math.abs(Math.sin(t * 3 + s)); }
  if (id === "walk") { dy -= 16 * Math.abs(Math.sin(t * 5 + s)); r += 2.6 * Math.sin(t * 5 + s); }
  if (id === "run") { dy -= 30 * Math.abs(Math.sin(t * 9 + s)); r += 4 * Math.sin(t * 9 + s) + 3; }
  if (id === "sob") { sy = 1 + 0.03 * Math.sin(t * 6 + s); dy += 4 * Math.sin(t * 6); }
  if (id === "talk") { sy = 1 + 0.022 * Math.sin(t * 9 + s) * Math.sin(t * 2.3); r += 1.6 * Math.sin(t * 2.6 + s); }
  if (id === "march") { dy -= 20 * Math.abs(Math.sin(t * 6.5)); r += 1.2 * Math.sin(t * 6.5); }
  if (id === "cheer") dy -= 26 * Math.abs(Math.sin(t * 4 + s));
  if (id === "flicker") { sy = 1 + 0.05 * Math.sin(t * 13 + s); }
  if (l.go) dx += l.go[0] * u, (dy += l.go[1] * u);
  if (id === "shiver") dx += 3 * Math.sin(t * 41 + s);
  const w = h * l.ar, br = at(l, t, "bright", l.bright ?? 1), dp = l.depth ?? 1, px = (cam.x * (dp - 1)), blr = at(l, t, "blur", bl) + (l.kf?.some((k) => k.blur !== undefined) ? 0 : 0);
  return (
    <>
      {l.shadow !== false && !l.blur && <div style={{ position: "absolute", left: x + dx + px - w * 0.42, top: y - h * 0.018, width: w * 0.84, height: h * 0.045, borderRadius: "50%", background: "#000", opacity: 0.3 * op, filter: "blur(4px)" }} />}
      <div style={{ position: "absolute", left: x + dx + px - w / 2, top: y + dy - h, width: w, height: h, opacity: op, transformOrigin: l.pivot || "50% 100%", transform: `rotate(${r}deg) scale(${(l.flip ? -1 : 1) * sc * sx},${sc * sy})`, filter: `${blr > 0.4 ? `blur(${blr}px) ` : ""}${br !== 1 ? `brightness(${br}) ` : ""}${l.sil ? "brightness(0) " : ""}${l.tint || ""}` || undefined }}>
        {l.cloth ? <Cloth src={staticFile(l.img)} w={w} h={h} t={t} s={s} amp={l.cloth * h * 0.022} /> : <Img src={staticFile(l.img)} style={{ width: w, height: h }} />}
      </div>
    </>
  );
};
const Cloth: React.FC<{ src: string; w: number; h: number; t: number; s: number; amp: number }> = ({ src, w, h, t, s, amp }) => {
  const N = 44; return <>{Array.from({ length: N }, (_, i) => { const y0 = Math.floor((i * h) / N), y1 = Math.min(h, Math.floor(((i + 1) * h) / N) + 3), k = i / N, g = Math.max(0, k - 0.34) / 0.66; return <div key={i} style={{ position: "absolute", left: -60, right: -60, top: y0, height: y1 - y0, overflow: "hidden" }}><Img src={src} style={{ position: "absolute", left: 60 + amp * g * g * Math.sin(t * 2.7 - k * 5 + s) + amp * 0.35 * g * Math.sin(t * 5.3 - k * 11 + s), top: -y0, width: w, height: h }} /></div>; })}</>;
};
const Word: React.FC<{ x: Txt; t: number }> = ({ x, t }) => {
  if (KIT3TXT.includes(x.k)) return <Kit3Text x={x} t={t} />;
  if (KIT2TXT.includes(x.k)) return <Kit2Text x={x} t={t} />;
  if (KITTXT.includes(x.k)) return <KitText x={x} t={t} />;
  const u = t - x.at; if (u < 0 || (x.end !== undefined && t > x.end)) return null;
  const p = mix(u, 0, 0.26, 0, 1, back), op = Math.min(1, u / 0.1) * (x.end !== undefined ? mix(t, x.end - 0.18, x.end, 1, 0) : 1), str = x.typed ? x.text.slice(0, Math.ceil(u * 26)) : x.text;
  const base: React.CSSProperties = { position: "absolute", left: x.x, top: x.y, whiteSpace: "nowrap", fontFamily: FONT, fontWeight: 900, fontSize: x.s, lineHeight: 1, opacity: op, transform: `translate(-50%,-50%) rotate(${x.rot || 0}deg) scale(${0.6 + 0.4 * p + 0.012 * u})` };
  if (x.k === "box") return <div style={{ ...base, color: "#fff", background: "#1b191a", padding: `${x.s * 0.22}px ${x.s * 0.38}px`, boxShadow: "7px 9px 0 rgba(0,0,0,.35)" }}>{str}</div>;
  if (x.k === "tag") return <div style={{ ...base, left: 26, top: 40, transform: "none", fontWeight: 800, color: "#fff", background: "#1b191a", padding: "9px 18px", borderRadius: 8 }}>{str}</div>;
  if (x.k === "quiet") return <div style={{ ...base, color: "#fff", fontWeight: 800, WebkitTextStroke: `${x.s * 0.17}px #14100c`, paintOrder: "stroke" as any }}>{str}</div>;
  if (x.k === "bubble") return <div style={{ ...base, color: "#1b191a", background: "#fff", border: "6px solid #1b191a", borderRadius: 40, padding: "20px 34px", fontWeight: 800 }}>{str}<div style={{ position: "absolute", left: 60, bottom: -30, width: 0, height: 0, borderLeft: "10px solid transparent", borderRight: "34px solid transparent", borderTop: "30px solid #1b191a" }} /></div>;
  const g = x.k === "red" ? ["#ff4133", "#c4150f"] : ["#ffc040", "#f48a12"], W = x.s * 0.95 * x.text.length + 200, H = x.s * 2, id = "g" + x.k;
  return (
    <div style={{ ...base, width: W, height: H }}><svg width={W} height={H} style={{ overflow: "visible" }}><defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset=".15" stopColor={g[0]} /><stop offset=".85" stopColor={g[1]} /></linearGradient></defs>
      {[1, 0].map((q) => <text key={q} x={W / 2 + (q ? x.s * 0.045 : 0)} y={H / 2 + x.s * 0.36 + (q ? x.s * 0.075 : 0)} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={x.s} fill={q ? "#14100c" : `url(#${id})`} stroke="#14100c" strokeWidth={x.s * (q ? 0.22 : 0.16)} strokeLinejoin="round" paintOrder="stroke">{str}</text>)}</svg></div>
  );
};
const Fx: React.FC<{ f: any; t: number }> = ({ f, t }) => {
  const o = mix(t, f.at || 0, (f.at || 0) + (f.dur || 0.6)) * (f.end ? mix(t, f.end, f.end + 0.5, 1, 0) : 1);
  if (f.k === "glow") { const k = 1 + 0.05 * Math.sin(t * 9) + 0.03 * Math.sin(t * 21); return <div style={{ position: "absolute", left: f.x - f.r * k, top: f.y - f.r * k * 0.8, width: 2 * f.r * k, height: 1.6 * f.r * k, borderRadius: "50%", background: `radial-gradient(closest-side,${f.c || "rgba(255,214,120,.9)"},rgba(255,170,60,.35) 50%,transparent)`, opacity: o * (f.op ?? 1) }} />; }
  if (f.k === "dark") return <div style={{ position: "absolute", inset: -900, background: f.c || "#0a0d24", opacity: o * (f.op ?? 0.7) }} />;
  if (f.k === "grade") return <div style={{ position: "absolute", inset: -900, background: f.c, mixBlendMode: "multiply", opacity: o * (f.op ?? 0.75) }} />;
  if (f.k === "grid") return <div style={{ position: "absolute", inset: -400, background: "#f3efe6", backgroundImage: "linear-gradient(#c9c3b6 3px,transparent 3px),linear-gradient(90deg,#c9c3b6 3px,transparent 3px)", backgroundSize: "92px 92px", backgroundPosition: `${t * 14}px ${t * 9}px` }} />;
  if (f.k === "motes") return <>{Array.from({ length: f.n || 40 }, (_, i) => { const r = (k: string) => random(k + i + (f.seed || "")), l = (r("l") + t * 0.1) % 1; return <div key={i} style={{ position: "absolute", left: r("x") * VP.w + 40 * Math.sin(t + i), top: (VP.h + 20) - l * (VP.h + 120), width: 3 + 7 * r("s"), height: 3 + 7 * r("s"), borderRadius: 9, background: f.c || "#ffd98a", opacity: o * Math.sin(l * Math.PI) * 0.85 }} />; })}</>;
  if (f.k === "stars") return <>{Array.from({ length: 120 }, (_, i) => <div key={i} style={{ position: "absolute", left: random("a" + i) * (VP.w + 380) - 190 - t * 5, top: random("b" + i) * (VP.h + 120) - 60, width: 2 + 3 * random("c" + i), height: 2 + 3 * random("c" + i), borderRadius: 5, background: "#fff", opacity: 0.25 + 0.6 * Math.abs(Math.sin(t * 0.8 + i)) }} />)}</>;
  if (f.k === "rays") return <svg viewBox={`0 0 ${VP.w} ${VP.h}`} style={{ position: "absolute", inset: 0, opacity: o * (f.op ?? 0.3) }}>{Array.from({ length: 20 }, (_, i) => <path key={i} transform={`rotate(${i * 18 + t * 6} ${f.x} ${f.y})`} d={`M${f.x},${f.y} l-90,-2000 h180Z`} fill={f.c || "#fff3c8"} />)}</svg>;
  if (f.k === "earth") return <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0, overflow: "visible" }}><defs><clipPath id="e"><circle cx={f.x} cy={f.y} r={f.r} /></clipPath></defs><circle cx={f.x} cy={f.y} r={f.r} fill="#1f4f74" stroke="#0b0d14" strokeWidth={12} /><g clipPath="url(#e)"><g transform={`translate(${-((t * 40) % 900)},0)`}>{[0, 900, 1800].map((q) => <g key={q} fill="#56a350" transform={`translate(${q},0)`}><path d={`M${f.x - 700},${f.y - 330} q120,-90 230,-20 q90,90 20,210 q-60,150 -150,90 q-110,-120 -100,-280Z`} /><path d={`M${f.x - 330},${f.y - 420} q190,-70 300,40 q60,140 -70,190 q-140,40 -220,-60Z`} /><path d={`M${f.x - 270},${f.y - 60} q160,-60 230,60 q10,180 -110,230 q-120,-90 -120,-290Z`} /></g>)}</g><circle cx={f.x + f.r * 0.35} cy={f.y + f.r * 0.1} r={f.r * 1.05} fill="none" stroke="#000" strokeWidth={f.r * 0.5} opacity={0.22} /></g></svg>;
  if (f.k === "strings") return <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>{f.to.map((q: number[], i: number) => <path key={i} d={`M${q[0]},${q[1]} Q${(q[0] + q[2]) / 2 + 14 * Math.sin(t * 3 + i)},${(q[1] + q[3]) / 2 + 40} ${q[2]},${q[3] - 14 * Math.abs(Math.sin(t * 3))}`} stroke="#14100c" strokeWidth={5} fill="none" opacity={o} />)}</svg>;
  if (f.k === "eyes") { const op = mix(t, f.at, f.at + 0.25), bk = (t - f.at) % 2.7 > 2.55 ? 0.1 : 1; return <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>{[-1, 1].map((d) => <g key={d} transform={`translate(${f.x + d * f.s},${f.y}) scale(${d * f.s / 60},${(op * bk * f.s) / 60})`}><ellipse rx={60} ry={34} fill="#ff2b1a" opacity={0.5} style={{ filter: "blur(16px)" }} /><path d="M-42,14 C-10,22 30,8 46,-24 C10,-20 -24,-10 -42,14Z" fill="#fff" stroke="#ff4a33" strokeWidth={5} /></g>)}</svg>; }
  return null;
};
const Verse: React.FC<{ v: any; t: number }> = ({ v, t }) => {
  const words = v.text.split(" "), rows: string[][] = [[]]; words.forEach((w: string) => { if ([...rows[rows.length - 1], w].join(" ").length > (v.cols || (VP.h > VP.w ? 20 : 40))) rows.push([]); rows[rows.length - 1].push(w); });
  let n = 0; const hl = v.hl, start = v.at || 0.4, per = v.dur / words.length;
  return (
    <div style={{ position: "absolute", left: v.x ?? VP.w / 2, top: v.y ?? (VP.h > VP.w ? 760 : 400), transform: "translate(-50%,-50%)", textAlign: "center", fontFamily: FONT, color: "#1b191a" }}>
      <div style={{ fontWeight: 900, fontSize: 72, borderBottom: "8px solid #1b191a", display: "inline-block", padding: "0 14px 6px", marginBottom: 34 }}>{v.ref}</div>
      {rows.map((r, i) => <div key={i} style={{ fontWeight: 600, fontSize: v.s || (VP.h > VP.w ? 76 : 54), lineHeight: 1.42, whiteSpace: "nowrap" }}>{r.map((w) => { const k = n++, s = v.times ? v.times[k] : start + k * per, on = k >= hl[0] && k <= hl[1]; return <span key={k} style={{ opacity: mix(t, s, s + 0.2, 0.12, 1), fontWeight: on ? 800 : 600, padding: "0 .13em", background: on ? `linear-gradient(90deg,#ffe22e ${mix(t, s, s + 0.25, 0, 100)}%,transparent 0)` : undefined }}>{w}</span>; })}</div>)}
    </div>
  );
};
const OUTL = { stroke: "#14100c", strokeWidth: 9, strokeLinejoin: "round" as const, strokeLinecap: "round" as const };
const Svg = KSvg;
const Tick: React.FC<{ ok: boolean; x: number; y: number; s: number; p: number }> = ({ ok, x, y, s, p }) => <g transform={`translate(${x},${y}) scale(${s})`}>{[13, 0].map((q) => <path key={q} pathLength={1} strokeDasharray={`${p} 2`} d={ok ? "M-24,0 L-6,20 L28,-24" : "M-22,-22 L22,22 M22,-22 L-22,22"} stroke={q ? "#14100c" : ok ? "#39c25a" : "#f0301f"} strokeWidth={13 + q} fill="none" strokeLinecap="round" strokeLinejoin="round" />)}</g>;
const FlameP = ({ t, s = 1 }: any) => <g transform={`scale(${s * (1 + 0.05 * Math.sin(t * 11))},${s * (1 + 0.09 * Math.sin(t * 14))}) skewX(${4 * Math.sin(t * 6)})`}><path d="M0,0 C-34,-10 -40,-52 -16,-84 C-10,-62 0,-66 2,-126 C30,-96 48,-52 30,-18 C24,-6 12,0 0,0Z" fill="#ff9a1f" {...OUTL} strokeWidth={7} /><path d="M2,-6 C-16,-14 -14,-38 2,-62 C18,-38 20,-14 2,-6Z" fill="#ffe98a" /></g>;
const DOORS = [[640, 700], [960, 700], [1280, 700], [640, 445], [960, 445], [1280, 445], [960, 190]];
const Calendar: React.FC<{ d: any; t: number }> = ({ d, t }) => {
  const z = d.zoom, f = z ? mix(t, z.at, z.at + (z.dur || 1)) : 0, D = z ? DOORS[z.n - 1] : [960, 500], k = 1 + ((z?.k || 1.7) - 1) * f, cx = 960 + (D[0] - 960) * f, cy = 520 + (D[1] - 520) * f;
  return (
    <Svg><defs><radialGradient id="soft"><stop offset="0" stopColor="#ffe9a0" stopOpacity=".95" /><stop offset=".45" stopColor="#ffcf4a" stopOpacity=".5" /><stop offset="1" stopColor="#ffb52e" stopOpacity="0" /></radialGradient></defs><g transform={`translate(960,540) scale(${k}) translate(${-cx},${-cy})`}>
      <path d="M400,880 L400,250 L960,-60 L1520,250 L1520,880Z" fill="#8f2430" {...OUTL} strokeWidth={14} /><path d="M400,880 L400,250 L470,212 L470,880Z" fill="#6f1a26" />
      <path d="M340,300 L960,-96 L1580,300 L1546,346 C1470,300 1420,330 1370,262 C1290,250 1260,190 1190,176 C1130,110 1040,90 960,36 C880,90 800,110 740,176 C660,190 640,250 560,262 C500,330 450,300 374,346Z" fill="#fff" {...OUTL} strokeWidth={13} />
      {Array.from({ length: 13 }, (_, i) => <circle key={i} cx={440 + i * 87} cy={862 + 8 * Math.sin(i)} r={11} fill={["#ffd23e", "#4fc36a", "#5aa9ff"][i % 3]} stroke="#14100c" strokeWidth={5} opacity={0.65 + 0.35 * Math.sin(t * 4 + i * 2)} />)}
      {DOORS.map(([x, y], i) => {
        const n = i + 1, o = d.open?.find((q: any) => q.n === n), p = o ? mix(t, o.at, o.at + 0.55) : 0, seven = n === 7, done = d.done?.includes(n), w = seven ? 104 : 96, h = seven ? 112 : 104, shake = seven && d.rattle && t > d.rattle && t < d.rattle + 0.9 ? 5 * Math.sin(t * 60) : 0, cur = d.glow === n;
        const pic = o?.img || d.pics?.[n];
        return <g key={n} transform={`translate(${x},${y}) rotate(${shake})`}>
          {(cur || (seven && d.leak)) && <circle r={250 + 16 * Math.sin(t * 5)} fill="url(#soft)" opacity={0.95} />}
          <path d={`M${-w},${h} L${-w},${-h * 0.35} C${-w},${-h * 1.15} ${w},${-h * 1.15} ${w},${-h * 0.35} L${w},${h}Z`} fill={p > 0 || done ? "#ffe6a3" : "#2b1220"} {...OUTL} strokeWidth={12} />
          {(p > 0 || done) && pic && <foreignObject x={-w + 6} y={-h * 0.8} width={2 * w - 12} height={h * 1.78}><div style={{ width: "100%", height: "100%", display: "flex", justifyContent: "center", alignItems: "flex-end", opacity: done ? 1 : p }}><Img src={staticFile(pic)} style={{ maxWidth: "96%", maxHeight: "98%", objectFit: "contain" }} /></div></foreignObject>}
          {!done && <g transform={`translate(${-w},0) scale(${1 - 1.75 * p},1) skewY(${-12 * Math.sin(p * Math.PI)}) translate(${w},0)`}><path d={`M${-w},${h} L${-w},${-h * 0.35} C${-w},${-h * 1.15} ${w},${-h * 1.15} ${w},${-h * 0.35} L${w},${h}Z`} fill={p > 0.57 ? "#7a4a22" : seven ? "#c9952c" : ["#2f7d57", "#3a68a8", "#b0572c"][i % 3]} {...OUTL} strokeWidth={10} />{p < 0.57 && <text y={seven ? -6 : 34} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={seven ? 82 : 100} fill="#fff" stroke="#14100c" strokeWidth={12} paintOrder="stroke">{n}</text>}
            {seven && p < 0.3 && <g transform="translate(0,48)" {...OUTL} strokeWidth={7}><path d="M-17,0 C-17,-34 17,-34 17,0" fill="none" /><path d="M-17,0 C-17,-34 17,-34 17,0" fill="none" stroke="#e9eef8" strokeWidth={6} /><rect x={-28} y={-2} width={56} height={44} rx={7} fill="#e8edf6" /><path d="M0,14 v12" /></g>}</g>}
          {done && d.cross && !seven && <Tick ok={false} x={0} y={10} s={2.1} p={d.crossAt ? mix(t, d.crossAt + i * 0.14, d.crossAt + i * 0.14 + 0.2) : 1} />}
          <path d={`M${-w - 14},${h} C${-w * 0.4},${h - 20} ${w * 0.4},${h + 6} ${w + 14},${h - 4} L${w + 14},${h + 18} L${-w - 14},${h + 18}Z`} fill="#fff" {...OUTL} strokeWidth={8} />
        </g>; })}
    </g></Svg>
  );
};
// The present that gets smaller: 6 paper layers (each its own colour and sign), layer 7 = the small golden box. d: x,y (bottom centre), s, lvl, tear (time), open (time, only lvl 7), label
const PAPERS = [["#c22a2f", "#f3c04a"], ["#e58a1d", "#fff0c0"], ["#263c7c", "#cfe0ff"], ["#2f7d4a", "#f0d060"], ["#7d828c", "#e9e2d2"], ["#b08d5a", "#2c5fa8"], ["#f0b73a", "#c22a2f"]];
const Sign: React.FC<{ n: number; c: string }> = ({ n, c }) => { const o = { stroke: "#14100c", strokeWidth: 7, strokeLinejoin: "round" as const, strokeLinecap: "round" as const };
  if (n === 1) return <g fill={c} {...o}><rect x={-12} y={-20} width={24} height={64} /><path d="M0,-24 C-20,-44 0,-56 2,-78 C22,-54 18,-36 0,-24Z" /></g>;
  if (n === 2) return <g fill={c} {...o}>{Array.from({ length: 12 }, (_, i) => <path key={i} transform={`rotate(${i * 30})`} d="M-9,-40 L0,-70 L9,-40Z" />)}<circle r={36} /></g>;
  if (n === 3) return <text y={36} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={110} fill={c} stroke="#14100c" strokeWidth={14} paintOrder="stroke">9</text>;
  if (n === 4) return <g fill={c} {...o}><path d="M0,-72 L36,-22 L18,-22 L48,24 L-48,24 L-18,-22 L-36,-22Z" /><rect x={-10} y={24} width={20} height={24} /></g>;
  if (n === 5) return <g fill={c} {...o}><rect x={-44} y={-54} width={88} height={100} /><path d="M-26,-30 H26 M-26,-8 H26 M-26,14 H6" fill="none" /></g>;
  if (n === 6) return <g fill={c} {...o}><path d="M-52,6 C-40,40 40,40 52,6 L68,-6 L44,-2 H-44Z" /><path d="M58,-10 C46,-24 58,-34 60,-50 C74,-34 70,-20 58,-10Z" fill="#ffb02e" /></g>;
  return <g fill={c} {...o}><path d="M0,-64 L14,-14 L64,0 L14,14 L0,64 L-14,14 L-64,0 L-14,-14Z" /></g>; };
const Box: React.FC<{ n: number; k: number; lid?: number }> = ({ n, k, lid = 0 }) => { const [a, b] = PAPERS[n - 1], w = 330, h = 460; return <g transform={`scale(${k})`} stroke="#14100c" strokeWidth={13} strokeLinejoin="round">
  <rect x={-w} y={-h} width={2 * w} height={h} fill={a} /><rect x={w - 70} y={-h} width={70} height={h} fill="#000" opacity={0.16} stroke="none" />{Array.from({ length: 8 }, (_, i) => <circle key={i} cx={-270 + (i % 4) * 180} cy={-380 + Math.floor(i / 4) * 290} r={15} fill={b} stroke="none" opacity={0.55} />)}
  <rect x={-42} y={-h} width={84} height={h} fill={b} /><g transform="translate(0,-215) scale(1.35)"><circle r={92} fill={a} /><Sign n={n} c={b} /></g>
  <g transform={`translate(${lid * 260},${-h - lid * 330}) rotate(${lid * 50})`}><rect x={-w - 28} y={-78} width={2 * w + 56} height={96} fill={a} /><rect x={-42} y={-78} width={84} height={96} fill={b} /><path d="M0,-78 C-170,-230 -230,-90 0,-78 C170,-230 230,-90 0,-78Z" fill={b} /><circle cy={-84} r={30} fill={b} /></g></g>; };
const Gift: React.FC<{ d: any; t: number }> = ({ d, t }) => { const n = d.lvl, k = (l: number) => (d.s || 1) * (1 - 0.095 * (l - 1)), u = d.tear !== undefined ? t - d.tear : -1, p = mix(u, 0, 0.75, 0, 1, out), op = d.open !== undefined ? mix(t, d.open, d.open + 0.7, 0, 1, out) : 0, wob = d.rattle && t > d.rattle && t < d.rattle + 0.8 ? 3 * Math.sin(t * 55) : 0.6 * Math.sin(t * 1.6), W = 2300, sh = [[-40, -820], [-70, -640], [-10, -520], [-60, -380], [0, -230], [-50, -90], [-20, 60]];
  const left = `M-${W},-900 L${sh.map((q) => q.join(",")).join(" L")} L-${W},60Z`, right = `M${W},-900 L${sh.map((q) => q.join(",")).join(" L")} L${W},60Z`, id = "tr" + n;
  return <Svg><defs><clipPath id={id + "a"}><path d={left} /></clipPath><clipPath id={id + "b"}><path d={right} /></clipPath><radialGradient id="gg"><stop offset="0" stopColor="#fff3c0" /><stop offset=".4" stopColor="#ffd45e" stopOpacity=".75" /><stop offset="1" stopColor="#ffb52e" stopOpacity="0" /></radialGradient></defs>
    <g transform={`translate(${d.x},${d.y}) rotate(${wob})`}><ellipse cy={4} rx={360 * k(n)} ry={26} fill="#000" opacity={0.3} />
      {(d.glow || op > 0) && <circle cy={-300 * k(n)} r={(d.glow ? 520 : 0) + 900 * op} fill="url(#gg)" opacity={0.9} />}
      {u >= 0 && n < 7 && <Box n={n + 1} k={k(n + 1) * (1 + 0.06 * Math.sin(Math.min(1, p) * Math.PI))} />}
      {p < 1 && (u < 0 ? <Box n={n} k={k(n)} lid={n === 7 ? op : 0} /> : [-1, 1].map((q) => <g key={q} transform={`translate(${q * 1150 * p},${-240 * Math.sin(p * Math.PI) + 380 * p * p}) rotate(${q * 46 * p})`} opacity={1 - Math.max(0, p - 0.75) * 4} clipPath={`url(#${id}${q < 0 ? "a" : "b"})`}><Box n={n} k={k(n)} /></g>))}
      {u >= 0 && u < 1.6 && Array.from({ length: 22 }, (_, i) => { const r = (z: string) => random(z + i + n), a = r("a") * 6.28, v = 300 + 700 * r("v"); return <path key={i} transform={`translate(${Math.cos(a) * v * u},${-300 * k(n) + Math.sin(a) * v * u + 700 * u * u}) rotate(${r("r") * 720 * u})`} d="M-24,-16 L20,-22 L26,12 L-14,20Z" fill={PAPERS[n - 1][i % 3 ? 0 : 1]} stroke="#14100c" strokeWidth={5} opacity={1 - u / 1.6} />; })}
      {d.label && u < 0 && <g transform={`translate(${-250 * k(n)},${-395 * k(n)}) rotate(-12) scale(${k(n)})`} stroke="#14100c" strokeWidth={9}><path d="M-120,-46 H96 L136,0 L96,46 H-120Z" fill="#fffaf0" /><text x={-10} y={20} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={54} fill="#14100c" stroke="none">{d.label}</text></g>}
    </g></Svg>; };
// Scoreboard MARK (red) : ANNA (blue). a = [mark, anna] before, b = after, hit = time of the change
const Score: React.FC<{ d: any; t: number }> = ({ d, t }) => { const s = d.s || 1, u = t - (d.at || 0), p = mix(u, 0, 0.4, 0, 1, back), hit = d.hit ?? 1e9, q = t >= hit ? 1 + 0.55 * Math.exp(-(t - hit) * 6) : 1; if (u < 0) return null;
  return <Svg><g transform={`translate(${d.x},${d.y}) scale(${s * p})`} stroke="#14100c" strokeWidth={10} strokeLinejoin="round">{[0, 1].map((i) => { const v = t >= hit ? d.b[i] : d.a[i], ch = d.b && d.a[i] !== d.b[i] && t >= hit; return <g key={i} transform={`translate(${i ? 235 : -235},0)`}><rect x={-215} y={-105} width={430} height={210} rx={26} fill={i ? "#2c5fa8" : "#c8202a"} /><text x={i ? 72 : -72} y={22} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={62} fill="#fff" stroke="none">{i ? "ANNA" : "MARK"}</text>
    <g transform={`translate(${i ? -125 : 125},0) scale(${ch ? q : 1})`}><rect x={-66} y={-76} width={132} height={152} rx={18} fill={ch ? "#ffe22e" : "#fffaf0"} /><text y={46} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={128} fill="#14100c" stroke="none">{v}</text></g></g>; })}</g></Svg>; };
// Buttons: subscribe / like, pressed by a cursor hand at `hit`
const Btn: React.FC<{ d: any; t: number }> = ({ d, t }) => { const u = t - (d.at || 0), p = mix(u, 0, 0.35, 0, 1, back), h = d.hit ?? 1e9, on = t >= h, pr = on ? 1 - 0.12 * Math.exp(-(t - h) * 7) * Math.cos((t - h) * 20) : 1; if (u < 0) return null;
  return <Svg><g transform={`translate(${d.x},${d.y}) scale(${(d.s || 1) * p * pr})`} stroke="#14100c" strokeWidth={11} strokeLinejoin="round" strokeLinecap="round">{d.kind === "sub" ? <><rect x={-330} y={-85} width={660} height={170} rx={34} fill={on ? "#5b5f69" : "#e3211b"} /><text y={28} textAnchor="middle" fontFamily={FONT} fontWeight={900} fontSize={82} fill="#fff" stroke="none">{on ? "SUBSCRIBED" : "SUBSCRIBE"}</text></> : <><circle r={170} fill={on ? "#2c5fa8" : "#fffaf0"} /><path d="M-78,-8 H-36 V88 H-78Z M-24,86 V-6 L16,-96 C44,-100 48,-74 40,-50 L30,-14 H78 C98,-12 100,12 88,22 C100,34 94,54 80,58 C88,72 76,88 62,88Z" fill={on ? "#fff" : "#cbbcbe"} /></>}
    <g transform={`translate(${(d.kind === "sub" ? 200 : 90) + 240 * (1 - mix(t, h - 0.6, h))},${60 + 260 * (1 - mix(t, h - 0.6, h))})`} opacity={mix(t, h - 0.7, h - 0.5)}><path d="M0,0 L0,118 L28,92 L50,140 L74,128 L52,82 L90,78Z" fill="#fff" /></g></g></Svg>; };
/** drawn for tall films too. All others are shown on a wide stage inside the tall picture: d.fit = how big (1 = the full width is seen), d.fy = its middle */
export const TALL = new Set([...Object.keys(DEV8), "pause", "disc", "pointers", "duel", "pills", "arches", "stage", "timer", "page", "crackword", "quietline", "notes", "x", "btn", ...CINEDEV]);
const Dev: React.FC<{ d: any; t: number }> = ({ d, t }) => { const inside = React.useContext(Stage);
  if (VP.h > VP.w && !inside && !TALL.has(d.k)) { const k = (1080 / 1920) * (d.fit || 1.16); return <Stage.Provider value={true}><div style={{ position: "absolute", left: 540 - 960 * k, top: (d.fy || 860) - 540 * k, width: 1920, height: 1080, transform: `scale(${k})`, transformOrigin: "0 0" }}><Dev1 d={d} t={t} /></div></Stage.Provider>; }
  return <Dev1 d={d} t={t} />; };
const Dev1: React.FC<{ d: any; t: number }> = ({ d, t }) => {
  const u = t - (d.at || 0), p = mix(u, 0, d.dur || 0.5), end = d.end !== undefined ? mix(t, d.end - 0.2, d.end, 1, 0) : 1;
  if (d.k === "calendar") return <Calendar d={d} t={t} />;
  if (KIT3DEV.includes(d.k)) return <Kit3Dev d={d} t={t} />;
  if (CINEDEV.includes(d.k)) return <CineDev d={d} t={t} />;
  if (SIGDEV.includes(d.k)) return <SigDev d={d} t={t} />;
  if (OUR[d.k]) return <OurDev d={d} t={t} />;
  if (KIT2DEV.includes(d.k)) return <Kit2Dev d={d} t={t} />;
  if (KITDEV.includes(d.k)) return <KitDev d={d} t={t} />;
  if (d.k === "gift") return <Gift d={d} t={t} />;
  if (d.k === "score") return <Score d={d} t={t} />;
  if (d.k === "btn") return <Btn d={d} t={t} />;
  if (u < 0 || end <= 0) return null;
  if (d.k === "check") return <>{d.items.map((q: any, i: number) => { const v = t - q.at; if (v < 0) return null; const a = mix(v, 0, 0.3, 0, 1, back), y = d.y + i * (d.gap || 118), s = d.s || 58; return <React.Fragment key={i}><div style={{ position: "absolute", left: d.x, top: y, transform: `translate(0,-50%) translateX(${-60 * (1 - a)}px)`, opacity: Math.min(1, a) * end, whiteSpace: "nowrap", fontFamily: FONT, fontWeight: 900, fontSize: s, lineHeight: 1, color: "#fff", background: "#1b191a", padding: `${s * 0.24}px ${s * 0.4}px` }}>{q.t}</div>{q.ok !== undefined && <Svg o={end}><Tick ok={q.ok} x={d.x - 58} y={y} s={1.5} p={mix(v, q.mark || 0.3, (q.mark || 0.3) + 0.25)} /></Svg>}</React.Fragment>; })}</>;
  if (d.k === "count") { const v = Math.round(mix(u, 0, d.dur, d.from, d.to, Easing.inOut(Easing.quad))); return <Word t={t} x={{ k: d.red ? "red" : "key", text: `${d.pre || ""}${d.sep ? v.toLocaleString("en-US") : v}${d.post || ""}`, x: d.x, y: d.y, s: d.s, at: d.at || 0, end: d.end }} />; }
  if (d.k === "map") { const q = mix(u, 0, d.dur || 1.6), P = d.pts as number[][], path = "M" + P.map((v) => v.join(",")).join(" L"); return <Svg o={end}><path d={path} pathLength={1} strokeDasharray={`${q} 2`} stroke="#14100c" strokeWidth={20} fill="none" strokeLinejoin="round" strokeLinecap="round" /><path d={path} pathLength={100} strokeDasharray={Array.from({ length: Math.ceil(q * 40) }, () => "1.5 1").join(" ") + " 0 200"} stroke="#ff4a33" strokeWidth={10} fill="none" />{d.pins?.map((v: any, i: number) => { const a = mix(t, v.at, v.at + 0.3, 0, 1, back); return a > 0 && <g key={i} transform={`translate(${v.x},${v.y}) scale(${a})`}><path d="M0,0 C-44,-56 -40,-104 0,-104 C40,-104 44,-56 0,0Z" fill="#f0301f" {...OUTL} strokeWidth={8} /><circle cy={-66} r={15} fill="#fff" stroke="#14100c" strokeWidth={6} /></g>; })}</Svg>; }
  if (d.k === "photo") { const a = mix(u, 0, 0.45, 0, 1, out), w = d.w, h = d.hh || w * 0.66; return <div style={{ position: "absolute", left: d.x - w / 2, top: d.y - h / 2 + (d.from === "down" ? 900 : -900) * (1 - a), width: w, height: h, border: "18px solid #fffdf6", boxShadow: "14px 18px 26px rgba(0,0,0,.45)", transform: `rotate(${(d.rot || 0) + 1.2 * Math.sin(t * 1.3) + 14 * (1 - a)}deg)`, overflow: "hidden", opacity: end, filter: d.bw ? "grayscale(1) contrast(1.1)" : undefined, background: "#333" }}>{d.bg && <Img src={staticFile(d.bg)} style={{ position: "absolute", width: "100%", height: "100%", objectFit: "cover" }} />}{(d.figs || []).map((g: any, i: number) => <Img key={i} src={staticFile(g.img)} style={{ position: "absolute", left: `${g.x}%`, bottom: `${g.b ?? 0}%`, height: `${g.h}%`, transform: `translateX(-50%) scaleX(${g.flip ? -1 : 1})` }} />)}{d.cap && <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, background: "rgba(20,16,12,.86)", color: "#fff", fontFamily: FONT, fontWeight: 900, fontSize: w * 0.075, textAlign: "center", padding: "6px 0" }}>{d.cap}</div>}{d.x_at !== undefined && <svg viewBox="-60 -40 120 80" style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }}><Tick ok={false} x={0} y={0} s={0.95} p={mix(t, d.x_at, d.x_at + 0.22)} /></svg>}</div>; }
  if (d.k === "x") return <Svg o={end}><Tick ok={!!d.ok} x={d.x} y={d.y} s={d.s} p={mix(u, 0, 0.24)} /></Svg>;
  if (d.k === "arrow") { const q = mix(u, 0, 0.5), [a, b, c, e] = d.p, mx = (a + c) / 2 + (d.bend || 0), my = (b + e) / 2 - 90, an = (Math.atan2(e - my, c - mx) * 180) / Math.PI; return <Svg o={end}>{["#14100c", d.c || "#fff"].map((c1, i) => <path key={i} d={`M${a},${b} Q${mx},${my} ${c},${e}`} pathLength={1} strokeDasharray={`${q} 2`} stroke={c1} strokeWidth={i ? 13 : 27} fill="none" strokeLinecap="round" />)}{q > 0.92 && <path transform={`translate(${c},${e}) rotate(${an})`} d="M22,0 L-34,-32 L-20,0 L-34,32Z" fill={d.c || "#fff"} {...OUTL} strokeWidth={8} />}</Svg>; }
  if (d.k === "spot") return <div style={{ position: "absolute", inset: -20, background: `radial-gradient(circle at ${d.x}px ${d.y}px,transparent ${d.r * 0.8}px,rgba(4,5,14,${0.86 * p * end}) ${d.r * 1.25}px)` }} />;
  if (d.k === "flame") { const o = d.out !== undefined ? mix(t, d.out, d.out + 0.35, 1, 0) : 1; return <Svg o={end}><defs><radialGradient id="fg"><stop offset="0" stopColor="#ffe08a" stopOpacity=".8" /><stop offset="1" stopColor="#ff9a2e" stopOpacity="0" /></radialGradient></defs><circle cx={d.x} cy={d.y - 50 * d.s} r={260 * d.s * (1 + 0.05 * Math.sin(t * 9))} fill="url(#fg)" opacity={o * p} /><g transform={`translate(${d.x},${d.y}) scale(${o * p})`}><FlameP t={t} s={d.s} /></g>{o < 1 && [0, 1, 2].map((i) => <circle key={i} cx={d.x + 14 * Math.sin(t * 3 + i)} cy={d.y - 60 - (t - d.out) * 130 - i * 34} r={12 + i * 6 + (t - d.out) * 10} fill="#c9ccd8" opacity={Math.max(0, 0.5 - (t - d.out) * 0.35)} />)}</Svg>; }
  if (d.k === "lights") return <>{d.p.map((q: any, i: number) => { const o = t < q[3] ? 1 : 0; return <div key={i} style={{ position: "absolute", left: q[0] - q[2], top: q[1] - q[2], width: q[2] * 2, height: q[2] * 2, borderRadius: 14, background: o ? "#ffd56b" : "#120f26", border: "8px solid #14100c", boxShadow: o ? "0 0 70px 22px rgba(255,200,80,.55)" : "none" }} />; })}</>;
  if (d.k === "letters") return <Svg o={end}>{Array.from({ length: d.n || 26 }, (_, i) => { const r = (k: string) => random(k + i), q = (r("l") + u * (0.28 + 0.2 * r("v"))) % 1; return <g key={i} transform={`translate(${960 + (r("x") - 0.5) * 2600 * q},${520 + (r("y") - 0.5) * 1700 * q}) rotate(${(r("r") - 0.5) * 300 * q}) scale(${0.25 + 1.5 * q})`} opacity={Math.min(1, q * 6)}><path d="M-48,-30 L48,-30 L48,34 L-48,34Z" fill="#f7ecd0" {...OUTL} strokeWidth={7} /><path d="M-48,-30 L0,10 L48,-30" fill="none" {...OUTL} strokeWidth={6} /><circle cy={14} r={11} fill="#c4150f" stroke="#14100c" strokeWidth={5} /></g>; })}</Svg>;
  if (d.k === "bars") return <><div style={{ position: "absolute", left: 0, right: 0, top: 0, height: 120 * p, background: "#000" }} /><div style={{ position: "absolute", left: 0, right: 0, bottom: 0, height: 120 * p, background: "#000" }} /></>;
  if (d.k === "clock") return <Svg o={end}><g transform={`translate(${d.x},${d.y}) scale(${d.s * (0.6 + 0.4 * p)})`}><circle r={170} fill="#f6f0e2" {...OUTL} strokeWidth={14} />{Array.from({ length: 12 }, (_, i) => <path key={i} transform={`rotate(${i * 30})`} d="M0,-146 v22" {...OUTL} strokeWidth={i % 3 ? 7 : 13} />)}<path d="M0,0 V-84" transform={`rotate(${u * (d.v || 60)})`} {...OUTL} strokeWidth={17} /><path d="M0,14 V-122" transform={`rotate(${u * (d.v || 60) * 12})`} {...OUTL} stroke="#c4150f" strokeWidth={10} /><circle r={13} /></g></Svg>;
  if (d.k === "comment") { const s = d.text as string, n = Math.floor(Math.max(0, u - 0.5) * 24); return <div style={{ position: "absolute", left: d.x - 500, top: d.y - 90 + 300 * (1 - mix(u, 0, 0.4, 0, 1, back)), width: 960, background: "#fff", border: "8px solid #1b191a", borderRadius: 34, padding: "30px 40px", boxShadow: "0 18px 40px rgba(0,0,0,.4)", display: "flex", alignItems: "center", gap: 28, fontFamily: FONT, opacity: end }}><div style={{ width: 86, height: 86, borderRadius: 60, background: "#f48a12", border: "6px solid #1b191a", flex: "none", color: "#fff", fontWeight: 900, fontSize: 32, display: "flex", alignItems: "center", justifyContent: "center" }}>YOU</div><div style={{ fontWeight: 800, fontSize: 46, color: "#1b191a", flex: 1 }}>{s.slice(0, n)}<span style={{ opacity: Math.sin(t * 9) > 0 ? 1 : 0 }}>|</span></div></div>; }
  if (d.k === "crack") return <Svg o={end}><path pathLength={1} strokeDasharray={`${mix(u, 0, 0.3)} 2`} d="M960,-20 L900,170 L1010,330 L880,520 L1000,700 L910,880 L980,1100" stroke="#14100c" strokeWidth={26} fill="none" strokeLinejoin="bevel" /></Svg>;
  if (d.k === "qs") return <>{Array.from({ length: d.n || 7 }, (_, i) => { const a = mix(t, (d.at || 0) + i * 0.13, (d.at || 0) + i * 0.13 + 0.3, 0, 1, back); return a > 0 && <div key={i} style={{ position: "absolute", left: d.x + (random("qx" + i) - 0.5) * d.w, top: d.y + (random("qy" + i) - 0.5) * d.hh + 16 * Math.sin(t * 2 + i), fontFamily: FONT, fontWeight: 900, fontSize: 90 + 90 * random("qs" + i), color: "#ffb02e", WebkitTextStroke: "14px #14100c", paintOrder: "stroke", transform: `rotate(${(random("qr" + i) - 0.5) * 50}deg) scale(${a})`, opacity: end } as any}>?</div>; })}</>;
  if (d.k === "dawn") return <div style={{ position: "absolute", left: d.x - 1600, top: d.y - 1600, width: 3200, height: 3200, borderRadius: "50%", background: `radial-gradient(circle,rgba(255,250,225,1) 0,rgba(255,226,140,.95) ${18 * p}%,rgba(255,190,80,.5) ${34 * p}%,transparent ${60 * p}%)`, opacity: end * (d.op ?? 1) }} />;
  if (d.k === "line") return <Svg o={end}><path d={d.d} pathLength={1} strokeDasharray={`${p} 2`} stroke="#14100c" strokeWidth={(d.w || 10) + 12} fill="none" strokeLinecap="round" /><path d={d.d} pathLength={1} strokeDasharray={`${p} 2`} stroke={d.c || "#ffd23e"} strokeWidth={d.w || 10} fill="none" strokeLinecap="round" /></Svg>;
  return null;
};
/** small disclaimer strip at the bottom of the picture (owner, 2026-12-26). film.json: video.note = { lines, from, to } in seconds of the film */
const Note: React.FC<{ n: { lines: string[]; from: number; to: number } }> = ({ n }) => {
  const t = useCurrentFrame() / useVideoConfig().fps, o = Math.min(1, Math.max(0, (t - n.from) / 0.4), Math.max(0, (n.to - t) / 0.4)); if (t < n.from || t > n.to) return null;
  return <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, padding: "14px 60px 18px", background: "rgba(8,8,14,.78)", color: "#fff", opacity: o, textAlign: "center", fontFamily: "Montserrat", fontWeight: 600, fontSize: VP.h > VP.w ? 26 : 29, lineHeight: 1.36 }}>{n.lines.map((l, i) => <div key={i}>{l}</div>)}</div>;
};
export type Video = { fps: number; scenes: Scene[]; audio?: string; logo?: string; format?: string; note?: { lines: string[]; from: number; to: number } };
const One: React.FC<{ s: Scene; t: number }> = ({ s, t }) => {
  const c = s.cam || {}, e = c.e === "lin" ? Easing.linear : io, g = (a: number[] | undefined, d: number) => (a ? mix(t, 0, s.d, a[0], a[1] ?? a[0], e) : d);
  const sd = (s.d * 97) % 6.28, z0 = c.z ? [1 + (c.z[0] - 1) * 1.25 + 0.03, 1 + ((c.z[1] ?? c.z[0]) - 1) * 1.45 + 0.03] : [1.03, 1.12], z = g(z0, 1.05), cam = { x: g(c.x, 0) * 1.5 + 15 * Math.sin(t * 0.9 + sd), y: g(c.y, 0) + 9 * Math.sin(t * 1.25 + sd * 2) }, bb = s.bgBright ? mix(t, s.bgBright[2] ?? 0, (s.bgBright[2] ?? 0) + 0.5, s.bgBright[0], s.bgBright[1]) : 1;
  // cam.k = [{t, x, y, z, d, cut}]: the camera travels inside one picture (old device A1): x, y = the point in the middle of the screen, z = how close, d = seconds of the move
  let zz = z; if (c.k) { let q = [c.k[0].x ?? VP.w / 2, c.k[0].y ?? VP.h / 2, c.k[0].z ?? 1]; for (const f of c.k.slice(1)) { const n = [f.x ?? VP.w / 2, f.y ?? VP.h / 2, f.z ?? 1], m = f.cut ? (t >= f.t ? 1 : 0) : mix(t, f.t, f.t + (f.d || 0.8)); q = q.map((v, i) => v + (n[i] - v) * m); } zz = q[2] + 0.035 * Math.min(1, t / Math.max(1, s.d)) + 0.02; const cl = (v: number, a: number, b: number) => Math.max(a, Math.min(b, v)); const hw = VP.w / 2, hh = VP.h / 2; cam.x = hw - cl(q[0] + 10 * Math.sin(t * 0.9 + sd), hw / zz - 128, VP.w + 128 - hw / zz); cam.y = hh - cl(q[1] + 6 * Math.sin(t * 1.2 + sd), hh / zz - 71, VP.h + 71 - hh / zz); }
  const tl = s.freeze !== undefined ? Math.min(t, s.freeze) : t;
  const sh = (s.shake || []).find((q) => t >= q && t < q + 0.45), sk = sh !== undefined ? [26 * Math.sin(t * 90) * (1 - (t - sh) / 0.45), 18 * Math.cos(t * 77) * (1 - (t - sh) / 0.45)] : [0, 0];
  const T = (b: boolean) => (s.texts || []).filter((x) => !!x.behind === b).map((x, i) => <Word key={i} x={x} t={t} />);
  return (
    <AbsoluteFill style={{ background: s.color || "#0a0c18", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `translate(${sk[0]}px,${sk[1]}px) scale(${zz}) translate(${cam.x}px,${cam.y}px)`, filter: s.bw !== undefined ? `grayscale(${mix(t, s.bw, s.bw + 0.4)})` : undefined }}>
        {s.bg && <Img src={staticFile(s.bg)} style={{ position: "absolute", left: -130 - (c.k ? 0 : cam.x * 0.55), top: -73 - (c.k ? 0 : cam.y * 0.45), width: VP.w + 260, height: VP.h + 146, objectFit: "cover", filter: `blur(${s.bgBlur ?? 3}px) brightness(${bb})` }} />}
        {(s.fx || []).filter((f) => !f.front).map((f, i) => <Fx key={i} f={f} t={t} />)}
        {!s.bg && !s.panels && s.color && (() => { const pale = s.color === "#e9e2d2", dark = s.color === "#050509" || s.color === "#020208"; return dark ? null : <svg viewBox="0 0 1920 1080" style={{ position: "absolute", left: -200, top: -120, width: 2320, height: 1320 }}>{Array.from({ length: 12 }, (_, i) => <path key={i} transform={`rotate(${i * 30 + t * 11} 960 560)`} d="M960,560 L650,-1200 L1270,-1200Z" fill={pale ? "#cfc3a8" : "#ffffff"} opacity={pale ? 0.34 : 0.075} />)}{Array.from({ length: 16 }, (_, i) => <circle key={i} cx={((random("dx" + i) * 2200 + t * (40 + 60 * random("dv" + i))) % 2200) - 140} cy={random("dy" + i) * 1080 + 26 * Math.sin(t * 1.3 + i)} r={8 + 26 * random("dr" + i)} fill={pale ? "#b9aa88" : "#ffffff"} opacity={pale ? 0.26 : 0.08} />)}</svg>; })()}
        {(s.panels || []).map((q: any, i: number) => { const a = mix(t, q.at || 0, (q.at || 0) + 0.45, 0, 1, out); return <div key={i} style={{ position: "absolute", left: q.x0, width: q.x1 - q.x0, top: q.up ? -1080 * (1 - a) : 1080 * (1 - a), height: 1080, overflow: "hidden", borderLeft: i ? "12px solid #fff" : undefined }}>{q.color && <div style={{ position: "absolute", inset: 0, background: q.color }} />}{q.bg && <Img src={staticFile(q.bg)} style={{ position: "absolute", left: (q.x1 - q.x0) / 2 - 1020 + (q.dx || 0), top: -34, width: 2040, height: 1148, objectFit: "cover", filter: `blur(4px) ${q.f || ""}` }} />}</div>; })}
        {(s.dev || []).filter((d) => d.z === "back").map((d, i) => <Dev key={i} d={d} t={t} />)}
        {T(true)}
        {(s.layers || []).filter((l) => !l.top).map((l, i) => <Fig key={i} l={l} t={tl} cam={cam} />)}
        {(s.fx || []).filter((f) => f.front === "in").map((f, i) => <Fx key={i} f={f} t={t} />)}
        {(s.dev || []).filter((d) => !d.z).map((d, i) => <Dev key={i} d={d} t={t} />)}
        {(s.layers || []).filter((l) => l.top).map((l, i) => <Fig key={i} l={l} t={tl} cam={cam} />)}
      </AbsoluteFill>
      {(s.fx || []).filter((f) => f.front === true).map((f, i) => <Fx key={i} f={f} t={t} />)}
      {s.verse && <Verse v={s.verse} t={t} />}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at center,transparent 58%,rgba(0,0,0,.5) 115%)" }} />
      {(s.dev || []).filter((d) => d.z === "front").map((d, i) => <Dev key={i} d={d} t={t} />)}
      {T(false)}
      {(s.dev || []).filter((d) => d.z === "top").map((d, i) => <Dev key={i} d={d} t={t} />)}
      {(s.sub || []).map(([a, b, x], i) => t >= a && t < b && <div key={i} style={{ position: "absolute", left: 0, right: 0, bottom: 22, textAlign: "center" }}><span style={{ fontFamily: FONT, fontWeight: 600, fontSize: 32, color: "#fff", background: "rgba(0,0,0,.62)", padding: "7px 18px", borderRadius: 8 }}>{x}</span></div>)}
    </AbsoluteFill>
  );
};
export const Flat: React.FC<{ video: Video }> = ({ video }) => {
  const f = useCurrentFrame(), { fps, width, height } = useVideoConfig(), T = f / fps; VP.w = width; VP.h = height; let a = 0, i = 0;
  while (i < video.scenes.length - 1 && T >= a + video.scenes[i].d - 1e-6) a += video.scenes[i++].d;
  const s = video.scenes[i], t = T - a, tr = s.trans || "cut";
  const prev = i > 0 && ["fade", "slide", "iris", "whip", "through", "tear"].includes(tr) && t < 0.45 ? video.scenes[i - 1] : null, p = mix(t, 0, 0.45);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {prev && <AbsoluteFill style={tr === "whip" ? { transform: `translateX(${-VP.w * p}px)`, filter: `blur(${22 * Math.sin(p * Math.PI)}px)` } : tr === "through" ? { transform: `scale(${1 + 2.6 * p})`, opacity: 1 - p, filter: `blur(${14 * p}px)` } : undefined}><One key={i - 1} s={prev} t={prev.d + t} /></AbsoluteFill>}
      <AbsoluteFill style={{ opacity: tr === "fade" ? p : tr === "through" ? mix(t, 0.12, 0.4) : 1, clipPath: tr === "iris" && t < 0.45 ? `circle(${115 * p}% at 50% 50%)` : tr === "tear" && t < 0.45 ? `polygon(${Array.from({ length: 13 }, (_, k) => `${100 - 112 * p + 6 * random("tr" + k)}% ${(k / 12) * 100}%`).join(",")},100% 100%,100% 0)` : undefined, transform: tr === "slide" && t < 0.45 ? `translateX(${VP.w * (1 - p)}px)` : tr === "whip" && t < 0.45 ? `translateX(${VP.w * (1 - p)}px)` : tr === "through" && t < 0.45 ? `scale(${0.72 + 0.28 * p})` : undefined, filter: tr === "blur" && t < 0.35 ? `blur(${26 * (1 - t / 0.35)}px)` : tr === "whip" && t < 0.45 ? `blur(${22 * Math.sin(p * Math.PI)}px)` : undefined }}><One key={i} s={s} t={t} /></AbsoluteFill>
      {tr === "shatter" && i > 0 && t < 0.75 && SHARDS.map((q, k) => <AbsoluteFill key={k} style={{ clipPath: q.clip, transform: `translate(${q.dx * 26 * t * t * 2}px,${q.dy * 22 * t * t * 2 + 900 * t * t}px) rotate(${q.r * t * 1.6}deg) scale(${1 - 0.25 * t})`, transformOrigin: `${46 + q.dx}% ${44 + q.dy}%`, opacity: mix(t, 0.45, 0.75, 1, 0), filter: `brightness(${1 + 0.5 * Math.max(0, 1 - t * 6)}) drop-shadow(0 0 3px #fff)` }}><One key={i - 1} s={video.scenes[i - 1]} t={video.scenes[i - 1].d} /></AbsoluteFill>)}
      {tr === "flash" && <AbsoluteFill style={{ background: "#fff", opacity: mix(t, 0, 0.3, 0.95, 0) }} />}
      {tr === "black" && <AbsoluteFill style={{ background: "#000", opacity: mix(t, 0, 0.4, 1, 0) }} />}
      {video.note && <Note n={video.note} />}
      {video.logo && <Img src={staticFile(video.logo)} style={VP.h > VP.w ? { position: "absolute", left: 44, top: 150, width: 250, opacity: 0.7 } : { position: "absolute", right: 30, top: 26, width: 270, opacity: 0.65 }} />}
      {video.audio && <Audio src={staticFile(video.audio)} />}
    </AbsoluteFill>
  );
};
/** check sheet: two moments of every shot, one per frame */
export const Sheet: React.FC<{ video: Video }> = ({ video }) => { const f = useCurrentFrame(), c = useVideoConfig(); VP.w = c.width; VP.h = c.height; const s = video.scenes[Math.min(video.scenes.length - 1, f >> 1)]; return <One key={f >> 1} s={s} t={s.d * (f % 2 ? 0.9 : 0.42)} />; };
/** three moments of every shot, for looking at the whole film */
export const Sheet3: React.FC<{ video: Video }> = ({ video }) => { const f = useCurrentFrame(), c = useVideoConfig(); VP.w = c.width; VP.h = c.height; const s = video.scenes[Math.min(video.scenes.length - 1, Math.floor(f / 3))]; return <One key={Math.floor(f / 3)} s={s} t={s.d * [0.22, 0.55, 0.93][f % 3]} />; };
