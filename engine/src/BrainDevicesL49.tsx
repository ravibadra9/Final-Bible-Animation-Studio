/** L48-L70 Editor's Brain custom visual devices extracted from 56 @bible.animations observations. */
import React from "react";
import { Easing, spring } from "remotion";
import { interpolate } from "./safe";
import type { TextBlock } from "./types";
import { BODY_FONT, TITLE_FONT } from "./fonts";
import { Title } from "./Text";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const INK = "#141414";
const ease3 = (x: number) => 1 - Math.pow(1 - x, 3);
type P = { t: TextBlock; f: number; fps: number; W: number; H: number };
const kIn = (f: number, at: number, len = 8) => interpolate(f - at, [0, len], [0, 1], { ...clamp, easing: ease3 });
const itemAt = (t: TextBlock, i: number, step = 15) => t.itemFrames?.[i] ?? t.frame + 6 + i * step;

/** L49: 50/50 Royal-Blue vs Amber-Orange tinted split with center seam and rival camp cards (`items[0..1]`). */
export const HemisphereSplit: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 10), its = t.items || ["VIEW A", "VIEW B"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: "50%", height: "100%",
        background: "linear-gradient(135deg, rgba(24,78,196,0.72), rgba(14,42,118,0.82))" }} />
      <div style={{ position: "absolute", right: 0, top: 0, width: "50%", height: "100%",
        background: "linear-gradient(225deg, rgba(218,96,18,0.72), rgba(138,48,10,0.82))" }} />
      <div style={{ position: "absolute", left: "50%", top: 0, bottom: 0, width: 5 * u, transform: "translateX(-50%)",
        background: "rgba(255,255,255,0.92)", boxShadow: `0 0 ${16 * u}px rgba(255,255,255,0.7)` }} />
      <div style={{ position: "absolute", left: W * 0.25, top: H * 0.44, transform: "translate(-50%, -50%)",
        background: "rgba(10,16,30,0.88)", padding: `${16 * u}px ${32 * u}px`, borderRadius: 16 * u,
        border: `${4 * u}px solid #7CC4FF`, boxShadow: `0 ${10 * u}px ${26 * u}px rgba(0,0,0,0.45)` }}>
        <Title text={`[${its[0]}]`} size={66} u={u} />
      </div>
      <div style={{ position: "absolute", left: W * 0.75, top: H * 0.44, transform: "translate(-50%, -50%)",
        background: "rgba(24,14,8,0.90)", padding: `${16 * u}px ${32 * u}px`, borderRadius: 16 * u,
        border: `${4 * u}px solid #FFB52E`, boxShadow: `0 ${10 * u}px ${26 * u}px rgba(0,0,0,0.45)` }}>
        <Title text={its[1]} size={66} u={u} tone="orange" />
      </div>
      {t.text ? (
        <div style={{ position: "absolute", left: W * 0.5, top: H * 0.80, transform: "translateX(-50%)" }}>
          <span style={{ background: "#101218", color: "#fff", padding: `${8 * u}px ${22 * u}px`, borderRadius: 10 * u,
            fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 36 * u, border: `${3 * u}px solid #EF9D17` }}>{t.text}</span>
        </div>
      ) : null}
    </div>
  );
};

/** L50: Crisp curved white parabolic horizon dividing normal zone above (`text`) from taboo/shadow realm below (`sub`). */
export const HorizonArc: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = interpolate(f - t.frame, [0, 18], [0, 1], { ...clamp, easing: ease3 });
  const cy = H * 0.54;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: cy, bottom: 0,
        background: "radial-gradient(ellipse at 50% 0%, rgba(10,12,18,0.72), rgba(5,6,10,0.92))", opacity: k }} />
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <path d={`M ${-20 * u} ${cy + 90 * u} Q ${W * 0.5} ${cy - 140 * u} ${W + 20 * u} ${cy + 90 * u}`}
          fill="none" stroke="white" strokeWidth={7 * u} strokeDasharray={W * 1.4} strokeDashoffset={W * 1.4 * (1 - k)} />
      </svg>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.25, transform: "translateX(-50%)", opacity: k }}>
        <Title text={t.text || "WITHIN BOUNDS"} size={84} u={u} />
      </div>
      {t.sub ? (
        <div style={{ position: "absolute", left: W * 0.5, top: H * 0.72, transform: "translateX(-50%)", opacity: kIn(f, t.frame + 10) }}>
          <Title text={t.sub} size={62} u={u} tone="red" />
        </div>
      ) : null}
    </div>
  );
};

/** L51: Translucent teal waterline rising on bottom half revealing connected glowing hex nodes (`items[]`). */
export const WaterlineSplit: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 14), its = t.items || ["SURFACE TEXT", "HIDDEN ECHO"];
  const wy = H * 0.50;
  const wave = Math.sin(f / 14) * 8 * u;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: 0, right: 0, top: wy + wave, bottom: 0,
        background: "linear-gradient(180deg, rgba(16,138,158,0.68) 0%, rgba(7,52,72,0.88) 100%)",
        borderTop: `${6 * u}px solid rgba(165,245,255,0.9)`, opacity: k }} />
      <svg width={W} height={H} style={{ position: "absolute", opacity: kIn(f, t.frame + 8) }}>
        <line x1={W * 0.34} y1={H * 0.72} x2={W * 0.66} y2={H * 0.72} stroke="#88F3FF" strokeWidth={5 * u} strokeDasharray={`${12 * u} ${8 * u}`} />
        <circle cx={W * 0.50} cy={H * 0.72} r={12 * u} fill="#EF9D17" stroke="white" strokeWidth={4 * u} />
      </svg>
      {[0, 1].map((i) => {
        const sp = spring({ frame: f - itemAt(t, i, 12), fps, config: { damping: 14, stiffness: 130 } });
        const cx = W * (i === 0 ? 0.30 : 0.70);
        return (
          <div key={i} style={{ position: "absolute", left: cx, top: H * 0.72,
            transform: `translate(-50%, -50%) scale(${sp})`,
            padding: `${18 * u}px ${30 * u}px`, borderRadius: 16 * u,
            background: "rgba(8,28,42,0.92)", border: `${4 * u}px solid #88F3FF`,
            boxShadow: `0 0 ${24 * u}px rgba(136,243,255,0.35)` }}>
            <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, color: "#FFFFFF", whiteSpace: "nowrap" }}>{its[i]}</div>
          </div>
        );
      })}
    </div>
  );
};

/** L57: Live Presence Curve Meter (0% -> 100%) across 3 spectrum stops (`items`) + Tracker Board card (`defs`). */
export const PresenceMeter: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 12), stops = t.items || ["SHADOW", "EARTH", "GLORY"], defs = t.defs || [];
  const pct = interpolate(f - t.frame, [6, 54], [0.12, 0.96], { ...clamp, easing: ease3 });
  const bw = W * 0.54;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      <div style={{ position: "absolute", left: W * 0.5 - bw / 2, top: H * 0.24, width: bw, background: "rgba(14,17,24,0.88)",
        borderRadius: 20 * u, padding: `${22 * u}px ${28 * u}px`, border: `${4 * u}px solid #29D2E4`,
        boxShadow: `0 ${12 * u}px ${30 * u}px rgba(0,0,0,0.45)` }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 12 * u, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#FFFFFF" }}>
          <span>{t.text || "SPECTRUM METER"}</span>
          <span style={{ color: "#29D2E4" }}>{Math.round(pct * 100)}%</span>
        </div>
        <div style={{ height: 26 * u, borderRadius: 999, background: "#232A3B", overflow: "hidden", border: `${2 * u}px solid rgba(255,255,255,0.25)` }}>
          <div style={{ width: `${pct * 100}%`, height: "100%", background: "linear-gradient(90deg, #D94032 0%, #EF9D17 52%, #29D2E4 100%)" }} />
        </div>
        <div style={{ display: "flex", justifyContent: "space-between", marginTop: 10 * u, fontFamily: BODY_FONT, fontWeight: 700, fontSize: 22 * u, color: "#D6DCE8" }}>
          {stops.map((s, i) => <span key={i}>{s}</span>)}
        </div>
        {defs.length ? (
          <div style={{ marginTop: 18 * u, display: "flex", flexWrap: "wrap", gap: 10 * u }}>
            {defs.map((d, i) => (
              <span key={i} style={{ background: "#1B2E3C", border: `${2 * u}px solid #29D2E4`, color: "#FFF", borderRadius: 8 * u,
                padding: `${6 * u}px ${14 * u}px`, fontFamily: BODY_FONT, fontWeight: 700, fontSize: 22 * u, opacity: kIn(f, itemAt(t, i, 14)) }}>
                <span style={{ color: "#EF9D17", marginRight: 6 * u }}>NEW!</span>{d}
              </span>
            ))}
          </div>
        ) : null}
      </div>
    </div>
  );
};

/** L58: Stacked checklist keeping ONLY active spoken row razor sharp while Gaussian blurring adjacent rows. */
export const BlurList: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, its = t.items || [];
  let active = 0;
  for (let i = 0; i < its.length; i++) if (f >= itemAt(t, i, 16)) active = i;
  return (
    <div style={{ position: "absolute", left: t.x * W, top: t.y * H, transform: "translate(-50%, -50%)", width: W * 0.56, pointerEvents: "none" }}>
      {t.text ? <div style={{ marginBottom: 18 * u }}><Title text={t.text} size={58} u={u} /></div> : null}
      <div style={{ display: "flex", flexDirection: "column", gap: 14 * u }}>
        {its.map((it, i) => {
          const isCur = i === active;
          return (
            <div key={i} style={{
              background: isCur ? "rgba(18,22,30,0.95)" : "rgba(18,22,30,0.68)",
              border: `${4 * u}px solid ${isCur ? "#EF9D17" : "rgba(255,255,255,0.22)"}`,
              borderRadius: 12 * u, padding: `${14 * u}px ${22 * u}px`,
              filter: isCur ? "none" : `blur(${4.5 * u}px)`,
              transform: `scale(${isCur ? 1.03 : 0.98})`,
              opacity: isCur ? 1 : 0.65,
            }}>
              <span style={{ fontFamily: TITLE_FONT, fontWeight: 800, fontSize: 34 * u, color: isCur ? "#FFFFFF" : "#B8C0CC" }}>
                {i + 1}. {it}
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** L60: Three parallel colored timeline tracks (`items[0..2]`) with yellow indicator arrow picking `focus` rail. */
export const RailTimeline: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, its = t.items || ["TRACK 1", "TRACK 2", "TRACK 3"], cols = ["#E53935", "#00ACC1", "#8E24AA"];
  const pick = t.focus ?? 1, k = kIn(f, t.frame, 10);
  return (
    <div style={{ position: "absolute", left: t.x * W, top: t.y * H, transform: "translate(-50%, -50%)", width: W * 0.74, opacity: k, pointerEvents: "none",
      background: "rgba(14,18,28,0.92)", padding: `${28 * u}px ${36 * u}px`, borderRadius: 22 * u,
      border: `${4 * u}px solid #1E2433`, boxShadow: `0 ${16 * u}px ${40 * u}px rgba(0,0,0,0.32)` }}>
      {t.text ? <div style={{ marginBottom: 16 * u, textAlign: "center" }}><Title text={t.text} size={50} u={u} /></div> : null}
      {its.map((it, i) => {
        const chosen = i === pick;
        const rk = kIn(f, itemAt(t, i, 12), 14);
        return (
          <div key={i} style={{ display: "flex", alignItems: "center", gap: 16 * u, margin: `${18 * u}px 0`, opacity: chosen || f < itemAt(t, pick, 12) ? 1 : 0.45 }}>
            <div style={{ width: 56 * u, height: 56 * u, borderRadius: "50%", background: cols[i % 3], border: `${4 * u}px solid #fff`,
              display: "flex", alignItems: "center", justifyContent: "center", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#fff" }}>
              {i + 1}
            </div>
            <div style={{ position: "relative", flex: 1, height: 22 * u, borderRadius: 999, background: "rgba(255,255,255,0.18)", overflow: "hidden",
              border: chosen ? `${3 * u}px solid #FFE14A` : "none" }}>
              <div style={{ width: `${rk * 100}%`, height: "100%", background: cols[i % 3] }} />
              {chosen && rk > 0.9 ? (
                <div style={{ position: "absolute", top: 0, bottom: 0, left: `${((f * 2.6) % 130) - 30}%`, width: "28%",
                  background: "linear-gradient(90deg, rgba(255,255,255,0), rgba(255,244,170,0.65), rgba(255,255,255,0))" }} />
              ) : null}
            </div>
            <div style={{ minWidth: W * 0.24, fontFamily: TITLE_FONT, fontWeight: 800, fontSize: 30 * u, color: chosen ? "#FFE14A" : "#fff",
              textShadow: `0 ${2 * u}px 0 #000` }}>{it}</div>
          </div>
        );
      })}
    </div>
  );
};

/** L61: Stationary hall aging tally counter incrementing steps (`fromN -> to`, e.g., `5 -> 40 YEARS`). */
export const AgingTally: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, lo = t.fromN ?? 5, hi = t.to ?? 40;
  const val = Math.round(interpolate(f - t.frame, [0, 65], [lo, hi], clamp) / 5) * 5 || lo;
  return (
    <div style={{ position: "absolute", left: t.x * W, top: t.y * H, transform: "translate(-50%, -50%)", textAlign: "center", pointerEvents: "none" }}>
      <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 150 * u, color: "#FFFFFF",
        textShadow: `0 ${6 * u}px 0 #000, 0 0 ${24 * u}px rgba(0,0,0,0.6)` }}>{val} {t.text || "YEARS"}</div>
    </div>
  );
};

/** L64: True-Crime Camcorder blinking REC viewfinder + ISO brackets + archival matrix grid. */
export const RecEvidence: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, blink = Math.floor(f / 15) % 2 === 0, its = t.items || ["EXHIBIT A", "EXHIBIT B", "EXHIBIT C"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", padding: 36 * u, boxSizing: "border-box" }}>
      <div style={{ position: "absolute", left: 40 * u, top: 34 * u, display: "flex", alignItems: "center", gap: 12 * u,
        background: "rgba(0,0,0,0.72)", padding: `${8 * u}px ${18 * u}px`, borderRadius: 8 * u }}>
        <span style={{ width: 18 * u, height: 18 * u, borderRadius: "50%", background: "#FF2A2A", opacity: blink ? 1 : 0.25 }} />
        <span style={{ fontFamily: "monospace", fontWeight: 900, fontSize: 28 * u, color: "#FFFFFF" }}>REC · {t.text || "ARCHIVAL FILE"}</span>
      </div>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.62, transform: "translate(-50%, -50%)", display: "flex", gap: 22 * u }}>
        {its.map((it, i) => (
          <div key={i} style={{ width: W * 0.20, padding: `${18 * u}px ${16 * u}px`, background: "#E8E8E8", border: `${5 * u}px solid #141414`,
            filter: "grayscale(1)", boxShadow: `0 ${10 * u}px ${18 * u}px rgba(0,0,0,0.5)`,
            opacity: kIn(f, itemAt(t, i, 10)), transform: `rotate(${(i - 1) * 3}deg)` }}>
            <div style={{ height: H * 0.14, background: "#2A2D34", marginBottom: 10 * u, display: "flex", alignItems: "center", justifyContent: "center",
              color: "#AAA", fontFamily: "monospace", fontSize: 24 * u }}>#[{i + 1}]</div>
            <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 24 * u, color: "#111", textAlign: "center" }}>{it}</div>
          </div>
        ))}
      </div>
    </div>
  );
};

/** L48: Three glowing hexagonal badges (`items[0..2]`). */
export const HexTrio: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, its = t.items || ["VIEW 1", "VIEW 2", "VIEW 3"];
  const cols = ["#2D8CE6", "#D93829", "#EF9D17"];
  return (
    <div style={{ position: "absolute", left: t.x * W, top: t.y * H, transform: "translate(-50%, -50%)", display: "flex", gap: 44 * u, pointerEvents: "none" }}>
      {its.slice(0, 3).map((it, i) => {
        const sp = spring({ frame: f - itemAt(t, i, 12), fps, config: { damping: 12, stiffness: 140 } });
        return (
          <div key={i} style={{ width: 240 * u, height: 260 * u, transform: `scale(${sp})`,
            clipPath: "polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%)",
            background: "#12151E", border: "none", display: "flex", alignItems: "center", justifyContent: "center",
            boxShadow: `inset 0 0 0 ${10 * u}px ${cols[i]}`, filter: `drop-shadow(0 0 ${16 * u}px ${cols[i]})` }}>
            <span style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, color: "#FFFFFF", textAlign: "center", padding: 14 * u }}>{it}</span>
          </div>
        );
      })}
    </div>
  );
};

/** L66: Vivid spectrum rainbow arch window framing bold center covenant text. */
export const RainbowArch: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 14), cx = W * 0.5, cy = H * 0.62, r = H * 0.36;
  const arcs = ["#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5", "#8E24AA"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {arcs.map((c, i) => {
          const ri = r - i * 16 * u;
          return <path key={i} d={`M ${cx - ri} ${cy} A ${ri} ${ri} 0 0 1 ${cx + ri} ${cy}`} fill="none" stroke={c} strokeWidth={15 * u} opacity={0.86} />;
        })}
      </svg>
      <div style={{ position: "absolute", left: cx, top: H * 0.56, transform: "translate(-50%, -50%)", textAlign: "center" }}>
        <Title text={t.text || "COVENANT PROMISE"} size={72} u={u} />
        {t.sub ? <div style={{ marginTop: 10 * u, fontFamily: BODY_FONT, fontWeight: 800, fontSize: 30 * u, color: "#FFF", background: "#141414", display: "inline-block", padding: `${6 * u}px ${18 * u}px`, borderRadius: 8 * u }}>{t.sub}</div> : null}
      </div>
    </div>
  );
};

/** L70: Giant stacked bold dark typography trapping centered accent pill inside negative space. */
export const TextCage: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 10), sc = interpolate(f - t.frame, [0, 75], [1.0, 1.14], clamp);
  return (
    <div style={{ position: "absolute", inset: 0, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
      pointerEvents: "none", opacity: k, transform: `scale(${sc})` }}>
      <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 270 * u, lineHeight: 0.85, color: "rgba(18,18,22,0.88)",
        letterSpacing: -6 * u, textShadow: `0 0 ${32 * u}px rgba(217,38,28,0.45)` }}>{(t.text || "EVIL").toUpperCase()}</div>
      {t.sub ? (
        <div style={{ marginTop: 18 * u, background: "#D9261C", color: "#FFFFFF", fontFamily: TITLE_FONT, fontWeight: 900,
          fontSize: 42 * u, padding: `${10 * u}px ${28 * u}px`, borderRadius: 10 * u }}>{t.sub}</div>
      ) : null}
    </div>
  );
};
