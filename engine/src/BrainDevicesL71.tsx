/** L71-L90 Editor's Brain custom visual devices extracted from 16 complete full-video @bible.animations studies (812.9 min). */
import React from "react";
import { spring } from "remotion";
import { interpolate } from "./safe";
import type { TextBlock } from "./types";
import { BODY_FONT, HAND_FONT, TITLE_FONT } from "./fonts";
import { Title } from "./Text";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const INK = "#141414";
const ease3 = (x: number) => 1 - Math.pow(1 - x, 3);
type P = { t: TextBlock; f: number; fps: number; W: number; H: number };
const kIn = (f: number, at: number, len = 8) => interpolate(f - at, [0, len], [0, 1], { ...clamp, easing: ease3 });
const itemAt = (t: TextBlock, i: number, step = 20) => t.itemFrames?.[i] ?? t.frame + 6 + i * step;

/** L71: Three crisp cyan/teal hexagonal theory portals + hand-drawn note arrow pointing to selected option. */
export const HexCallback: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, its = t.items || ["THEORY #1 · SHEM", "THEORY #2 · TYPE", "THEORY #3 · CHRIST"];
  const pick = t.focus ?? 2;
  const pickAt = itemAt(t, 3, 24);
  const kArrow = kIn(f, pickAt, 12);
  const cols = ["#38D6FF", "#2EC4B6", "#FFC13B"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none",
      background: "radial-gradient(circle at 50% 62%, rgba(12,72,98,0.42), rgba(6,10,16,0.78))" }}>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.44, transform: "translate(-50%, -50%)", display: "flex", gap: 46 * u }}>
        {its.slice(0, 3).map((it, i) => {
          const sp = spring({ frame: f - itemAt(t, i, 14), fps, config: { damping: 12, stiffness: 135 } });
          const isPick = i === pick;
          const dim = kArrow > 0.2 && !isPick ? 1 - 0.55 * kArrow : 1;
          const pulse = isPick ? 1 + 0.08 * kArrow : 1;
          return (
            <div key={i} style={{ width: 256 * u, height: 280 * u, transform: `scale(${sp * pulse})`, opacity: dim,
              clipPath: "polygon(50% 0%, 100% 25%, 100% 75%, 50% 100%, 0% 75%, 0% 25%)",
              background: "#0B1622", display: "flex", alignItems: "center", justifyContent: "center",
              boxShadow: `inset 0 0 0 ${10 * u}px ${cols[i % 3]}`,
              filter: `drop-shadow(0 0 ${(isPick ? 26 : 14) * u}px ${cols[i % 3]})` }}>
              <span style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#FFFFFF", textAlign: "center", padding: 18 * u, lineHeight: 1.15 }}>{it}</span>
            </div>
          );
        })}
      </div>
      {kArrow > 0.02 ? (
        <svg width={W} height={H} style={{ position: "absolute", opacity: kArrow }}>
          <path d={`M ${W * 0.68} ${H * 0.80} Q ${W * 0.72} ${H * 0.72} ${W * 0.70} ${H * 0.62}`}
            fill="none" stroke="#FFFFFF" strokeWidth={5 * u} strokeLinecap="round"
            strokeDasharray={320 * u} strokeDashoffset={320 * u * (1 - kArrow)} />
          <polygon points={`${W * 0.70},${H * 0.61} ${W * 0.688},${H * 0.64} ${W * 0.714},${H * 0.638}`} fill="#FFFFFF" />
        </svg>
      ) : null}
      {t.sub && kArrow > 0.15 ? (
        <div style={{ position: "absolute", left: W * 0.68, top: H * 0.82, transform: "translateX(-50%)", opacity: kArrow,
          fontFamily: HAND_FONT, fontWeight: 700, fontSize: 34 * u, color: "#D6F5FF", textShadow: "0 3px 10px rgba(0,0,0,0.9)" }}>
          {t.sub}
        </div>
      ) : null}
    </div>
  );
};

/** L72: Translucent glowing white edge aura separation + compact bottom pill verse bar (clears left device badge). */
export const HaloPillVerse: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 12), kBar = kIn(f, t.frame + 18, 12);
  const pulse = 1 + 0.04 * Math.sin(f / 14);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.45, width: 520 * u, height: 520 * u,
        transform: `translate(-50%, -50%) scale(${pulse})`, borderRadius: "50%", opacity: k * 0.68,
        background: "radial-gradient(circle, rgba(255,255,255,0.65) 0%, rgba(168,225,255,0.28) 45%, rgba(0,0,0,0) 72%)" }} />
      <div style={{ position: "absolute", left: W * 0.62, bottom: H * 0.075, width: W * 0.58,
        transform: `translate(-50%, ${(1 - kBar) * 24 * u}px)`, opacity: kBar,
        background: "rgba(16, 28, 46, 0.90)", border: `${3 * u}px solid rgba(155, 222, 255, 0.55)`,
        borderRadius: 22 * u, padding: `${16 * u}px ${28 * u}px`, boxShadow: `0 ${12 * u}px ${28 * u}px rgba(0,0,0,0.45)` }}>
        {t.ref ? <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FFC23E", marginBottom: 4 * u, letterSpacing: 1 * u }}>{t.ref}</div> : null}
        <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 26 * u, color: "#FFFFFF", lineHeight: 1.28 }}>{t.text}</div>
      </div>
    </div>
  );
};

/** L73: Vertical escalating stack of black rounded accusation/identity pills directly atop hero head ("YOU" stack). */
export const YouHatStack: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, its = t.items || ["YOU", "PRIDE", "BLIND", "CALLED"];
  const cx = (t.x || 0.5) * W, baseY = (t.y || 0.44) * H;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {its.map((it, i) => {
        const at = itemAt(t, i, 24);
        const sp = spring({ frame: f - at, fps, config: { damping: 11, stiffness: 185 } });
        if (f < at) return null;
        const rot = ((i % 2 === 0 ? -1 : 1) * (i === 0 ? 0 : 2.5));
        const y = baseY - i * 62 * u;
        const isFirst = i === 0;
        return (
          <div key={i} style={{ position: "absolute", left: cx, top: y,
            transform: `translate(-50%, -50%) scale(${sp}) rotate(${rot}deg)`,
            background: isFirst ? "#111216" : "#1A1B20", color: isFirst ? "#FFFFFF" : "#FFBE3B",
            border: `${3 * u}px solid #FFFFFF`, borderRadius: 12 * u,
            padding: `${7 * u}px ${22 * u}px`, boxShadow: `0 ${6 * u}px 0 rgba(0,0,0,0.5)`,
            fontFamily: TITLE_FONT, fontWeight: 900, fontSize: (isFirst ? 36 : 30) * u, whiteSpace: "nowrap" }}>
            {it}
          </div>
        );
      })}
    </div>
  );
};

/** L74: Numbered Mosaic Censorship Split (1) | (2) masking twin contrasting/taboo panels cleanly. */
export const MosaicSplit: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, its = t.items || ["CASE ONE", "CASE TWO"];
  const k = kIn(f, t.frame, 10);
  const blockSize = 28 * u;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      {[0, 1].map((i) => {
        const lx = i === 0 ? W * 0.08 : W * 0.52;
        const sp = spring({ frame: f - itemAt(t, i, 22), fps, config: { damping: 13, stiffness: 150 } });
        return (
          <div key={i} style={{ position: "absolute", left: lx, top: H * 0.16, width: W * 0.40, height: H * 0.64,
            borderRadius: 16 * u, overflow: "hidden", border: `${5 * u}px solid #141414`,
            background: "rgba(35,38,48,0.62)", backdropFilter: "blur(8px)",
            backgroundImage: `repeating-linear-gradient(0deg, rgba(255,255,255,0.08) 0px, rgba(255,255,255,0.08) ${blockSize}px, rgba(0,0,0,0.14) ${blockSize}px, rgba(0,0,0,0.14) ${blockSize * 2}px), repeating-linear-gradient(90deg, rgba(255,255,255,0.07) 0px, rgba(255,255,255,0.07) ${blockSize}px, rgba(0,0,0,0.12) ${blockSize}px, rgba(0,0,0,0.12) ${blockSize * 2}px)` }}>
            <div style={{ position: "absolute", left: "50%", top: "48%", transform: `translate(-50%, -50%) scale(${sp})`,
              width: 118 * u, height: 118 * u, borderRadius: "50%", background: "#FFFFFF", border: `${6 * u}px solid #141414`,
              boxShadow: `0 ${8 * u}px 0 rgba(0,0,0,0.45)`, display: "flex", alignItems: "center", justifyContent: "center",
              fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 64 * u, color: "#141414" }}>
              {i + 1}
            </div>
            <div style={{ position: "absolute", left: "50%", bottom: 26 * u, transform: "translateX(-50%)",
              background: "#141414", color: "#FFC23E", padding: `${6 * u}px ${20 * u}px`, borderRadius: 8 * u,
              fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, whiteSpace: "nowrap" }}>{its[i]}</div>
          </div>
        );
      })}
    </div>
  );
};

/** L75: Concentric radiating gold halo rays + 360-degree olive-leaf wreath framing centered hero/prop. */
export const HaloWreath: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 14), rot = (f - t.frame) * 0.22;
  const cx = W * 0.5, cy = H * 0.48, r = H * 0.34;
  const leaves = 24;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {[1.18, 0.94, 0.72].map((m, idx) => (
          <circle key={idx} cx={cx} cy={cy} r={r * m} fill="none" stroke="rgba(255,212,96,0.34)" strokeWidth={8 * u} strokeDasharray={`${26 * u} ${18 * u}`} />
        ))}
        <g transform={`translate(${cx}, ${cy}) rotate(${rot})`}>
          {Array.from({ length: leaves }, (_, i) => {
            const a = (i / leaves) * 360;
            return (
              <g key={i} transform={`rotate(${a}) translate(${r * 0.96}, 0)`}>
                <ellipse cx={0} cy={-8 * u} rx={16 * u} ry={7 * u} transform="rotate(-28)" fill="#E7C86E" stroke="#5A420A" strokeWidth={2 * u} />
                <ellipse cx={0} cy={8 * u} rx={16 * u} ry={7 * u} transform="rotate(28)" fill="#FFF2B8" stroke="#5A420A" strokeWidth={2 * u} />
              </g>
            );
          })}
        </g>
      </svg>
      {t.text ? (
        <div style={{ position: "absolute", left: cx, top: H * 0.12, transform: "translateX(-50%)" }}>
          <Title text={t.text} size={62} u={u} tone="gold" />
        </div>
      ) : null}
    </div>
  );
};

/** L76: Circular Phase-Loop Arrow Bridge ("PHASE #8 HEAVEN" -> "PHASE #1 EDEN"). */
export const PhaseLoop: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, its = t.items || ["PHASE #8 · HEAVEN", "PHASE #1 · EDEN"];
  const spL = spring({ frame: f - t.frame, fps, config: { damping: 14, stiffness: 130 } });
  const kLine = kIn(f, t.frame + 16, 22);
  const spR = spring({ frame: f - (t.frame + 30), fps, config: { damping: 14, stiffness: 130 } });
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <line x1={W * 0.34} y1={H * 0.50} x2={W * 0.34 + W * 0.32 * kLine} y2={H * 0.50}
          stroke="#FFC23E" strokeWidth={10 * u} strokeLinecap="round" />
        {kLine > 0.85 ? <polygon points={`${W * 0.67},${H * 0.50} ${W * 0.642},${H * 0.472} ${W * 0.642},${H * 0.528}`} fill="#FFC23E" /> : null}
      </svg>
      {[{ x: 0.25, sp: spL, txt: its[0], col: "#2FC4B2" }, { x: 0.75, sp: spR, txt: its[1], col: "#FFC23E" }].map((c, idx) => (
        <div key={idx} style={{ position: "absolute", left: W * c.x, top: H * 0.50,
          transform: `translate(-50%, -50%) scale(${c.sp})`, width: 290 * u, height: 290 * u, borderRadius: "50%",
          background: "radial-gradient(circle at 50% 35%, #20324A, #0D1420)", border: `${8 * u}px solid ${c.col}`,
          boxShadow: `0 0 ${32 * u}px ${c.col}55`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", padding: 20 * u }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 32 * u, color: "#FFFFFF", textAlign: "center", lineHeight: 1.15 }}>{c.txt}</div>
        </div>
      ))}
      {t.text ? (
        <div style={{ position: "absolute", left: W * 0.5, top: H * 0.16, transform: "translateX(-50%)" }}>
          <Title text={t.text} size={64} u={u} />
        </div>
      ) : null}
    </div>
  );
};

/** L77: Three sharp vertical multi-panel slice bands (`items[0..2]`) wiping smoothly upward with crisp white borders. */
export const SliceTriptych: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, its = t.items || ["PROPHET", "PRIEST", "KING"];
  const tints = ["rgba(24,62,108,0.45)", "rgba(138,76,20,0.45)", "rgba(116,24,28,0.45)"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {[0, 1, 2].map((i) => {
        const k = kIn(f, itemAt(t, i, 18), 14);
        const clipY = (1 - k) * 100;
        return (
          <div key={i} style={{ position: "absolute", left: `${i * 33.33}%`, top: 0, width: "33.34%", height: "100%",
            borderRight: i < 2 ? `${6 * u}px solid #FFFFFF` : "none",
            background: tints[i], clipPath: `inset(${clipY}% 0 0 0)` }}>
            <div style={{ position: "absolute", left: "50%", top: H * 0.16, transform: "translateX(-50%)",
              background: "#141414", color: "#FFC23E", padding: `${8 * u}px ${22 * u}px`, borderRadius: 10 * u,
              border: `${3 * u}px solid #FFFFFF`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, whiteSpace: "nowrap" }}>
              {its[i]}
            </div>
          </div>
        );
      })}
    </div>
  );
};

/** L78: Rounded grid-paper Speech-Pointer Scripture Bubble pointing cleanly left/right toward active speaker. */
export const SpeechVerse: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, sp = spring({ frame: f - t.frame, fps, config: { damping: 14, stiffness: 150 } });
  const cx = (t.x || 0.64) * W, cy = (t.y || 0.44) * H;
  const ptLeft = (t.point?.[0] ?? 0.35) < (t.x || 0.64);
  return (
    <div style={{ position: "absolute", left: cx, top: cy, width: W * 0.44,
      transform: `translate(-50%, -50%) scale(${sp})`, pointerEvents: "none" }}>
      <div style={{ position: "relative", background: "#F8F6EE", border: `${5 * u}px solid #141414`, borderRadius: 22 * u,
        padding: `${24 * u}px ${28 * u}px`, boxShadow: `0 ${14 * u}px ${28 * u}px rgba(0,0,0,0.42)`,
        backgroundImage: "linear-gradient(to right, rgba(0,0,0,0.05) 1px, transparent 1px), linear-gradient(to bottom, rgba(0,0,0,0.05) 1px, transparent 1px)",
        backgroundSize: `${24 * u}px ${24 * u}px` }}>
        {t.ref ? <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#D95D0C", marginBottom: 8 * u }}>{t.ref}</div> : null}
        <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 28 * u, color: "#141414", lineHeight: 1.32 }}>{t.text}</div>
        <div style={{ position: "absolute", bottom: -26 * u, left: ptLeft ? 48 * u : undefined, right: ptLeft ? undefined : 48 * u,
          width: 0, height: 0, borderLeft: `${18 * u}px solid transparent`, borderRight: `${18 * u}px solid transparent`,
          borderTop: `${26 * u}px solid #141414` }} />
      </div>
    </div>
  );
};

/** L79: Neon-magenta/crimson wireframe constellation pyramid dividing spiritual tiers + animated horizontal scan laser. */
export const NeonPyramid: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 18), its = t.items || ["THRONE GUARDIANS", "ARCHANGELS", "PRINCIPALITIES", "MINIONS"];
  const cx = W * 0.56, topY = H * 0.16, botY = H * 0.86, halfW = W * 0.28;
  const scanY = topY + ((f - t.frame) % 90) / 90 * (botY - topY);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <polygon points={`${cx},${topY} ${cx + halfW},${botY} ${cx - halfW},${botY}`}
          fill="rgba(22,8,28,0.78)" stroke="#FF3B7F" strokeWidth={6 * u} />
        {[0.25, 0.50, 0.75].map((p, i) => {
          const y = topY + (botY - topY) * p;
          const hw = halfW * p;
          return <line key={i} x1={cx - hw} y1={y} x2={cx + hw} y2={y} stroke="#FF3B7F" strokeWidth={4 * u} opacity={0.85} />;
        })}
        <line x1={cx - halfW * 0.9} y1={scanY} x2={cx + halfW * 0.9} y2={scanY} stroke="#74F9FF" strokeWidth={4 * u} opacity={0.8} />
      </svg>
      {its.slice(0, 4).map((it, i) => (
        <div key={i} style={{ position: "absolute", left: cx, top: topY + (botY - topY) * ((i + 0.62) / 4),
          transform: "translate(-50%, -50%)", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: (i === 0 ? 22 : 28) * u,
          color: "#FFFFFF", textShadow: "0 0 12px #FF3B7F", opacity: kIn(f, itemAt(t, i, 14)), whiteSpace: "nowrap" }}>{it}</div>
      ))}
    </div>
  );
};

/** L80: Crimson Marionette Puppeteer control bar + taut white strings descending onto globe below. */
export const PuppetStrings: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 14);
  const sway = Math.sin(f / 8) * 10 * u;
  const targets = [0.36, 0.44, 0.50, 0.56, 0.64];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {targets.map((tx, i) => {
          const sx = W * (0.42 + i * 0.04) + sway * 0.5;
          const ex = W * tx + sway;
          return (
            <g key={i}>
              <line x1={sx} y1={H * 0.36} x2={ex} y2={H * 0.72} stroke="rgba(255,255,255,0.88)" strokeWidth={3.5 * u} />
              <circle cx={ex} cy={H * 0.72} r={6 * u} fill="#FF3D33" stroke="#FFFFFF" strokeWidth={2 * u} />
            </g>
          );
        })}
      </svg>
      {t.text ? (
        <div style={{ position: "absolute", left: W * 0.5, top: H * 0.14, transform: "translateX(-50%)" }}>
          <Title text={t.text} size={66} u={u} tone="red" />
        </div>
      ) : null}
    </div>
  );
};

/** L81: Twin white-bordered Setup & Payoff polaroid frames connected by graduated tick-ruler timeline ("20 YEARS"). */
export const PolaroidRuler: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, its = t.items || ["THE SETUP", "THE PAYOFF"];
  const spL = spring({ frame: f - t.frame, fps, config: { damping: 14, stiffness: 130 } });
  const spR = spring({ frame: f - (t.frame + 26), fps, config: { damping: 14, stiffness: 130 } });
  const kBar = kIn(f, t.frame + 12, 18);
  const ticks = 15;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <svg width={W} height={H} style={{ position: "absolute", opacity: kBar }}>
        <line x1={W * 0.33} y1={H * 0.52} x2={W * 0.33 + W * 0.34 * kBar} y2={H * 0.52} stroke="#EF9D17" strokeWidth={6 * u} />
        {Array.from({ length: ticks }, (_, i) => {
          const x = W * 0.34 + (W * 0.32 * i) / (ticks - 1);
          const th = i % 3 === 0 ? 22 * u : 12 * u;
          return <line key={i} x1={x} y1={H * 0.52 - th} x2={x} y2={H * 0.52 + th} stroke="#EF9D17" strokeWidth={3 * u} />;
        })}
      </svg>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.44, transform: "translate(-50%, -50%)", opacity: kBar,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 38 * u, color: "#FFC23E", textShadow: "0 3px 8px rgba(0,0,0,0.8)" }}>{t.sub || "20 YEARS"}</div>
      {[{ x: 0.22, rot: -4, sp: spL, txt: its[0], col: "#356A9E" }, { x: 0.78, rot: 4, sp: spR, txt: its[1], col: "#A64526" }].map((c, idx) => (
        <div key={idx} style={{ position: "absolute", left: W * c.x, top: H * 0.52,
          transform: `translate(-50%, -50%) scale(${c.sp}) rotate(${c.rot}deg)`,
          width: 310 * u, padding: `${16 * u}px ${16 * u}px ${24 * u}px`, background: "#F8F6F0",
          boxShadow: `0 ${18 * u}px ${32 * u}px rgba(0,0,0,0.55)`, borderRadius: 6 * u }}>
          <div style={{ height: 195 * u, background: `linear-gradient(135deg, ${c.col}, #161820)`, borderRadius: 4 * u,
            display: "flex", alignItems: "center", justifyContent: "center", color: "#FFFFFF",
            fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 36 * u, textAlign: "center", padding: 12 * u }}>{c.txt}</div>
          <div style={{ marginTop: 12 * u, fontFamily: HAND_FONT, fontWeight: 800, fontSize: 28 * u, color: "#141414", textAlign: "center" }}>{c.txt}</div>
        </div>
      ))}
    </div>
  );
};

/** L82: Serpentine S-curve boustrophedon ribbon chapter corridor carrying sequential chapter markers & moving node. */
export const SerpentineRoad: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, its = t.items || ["CH 1", "CH 2", "CH 3", "CH 4", "CH 5"];
  const k = kIn(f, t.frame, 18);
  const pathD = `M ${W * 0.16} ${H * 0.26} L ${W * 0.80} ${H * 0.26} A ${H * 0.11} ${H * 0.11} 0 0 1 ${W * 0.80} ${H * 0.48} L ${W * 0.20} ${H * 0.48} A ${H * 0.11} ${H * 0.11} 0 0 0 ${W * 0.20} ${H * 0.70} L ${W * 0.84} ${H * 0.70}`;
  const coords = [[0.24, 0.26], [0.68, 0.26], [0.50, 0.48], [0.32, 0.70], [0.78, 0.70]];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <path d={pathD} fill="none" stroke="#9B673D" strokeWidth={46 * u} strokeLinecap="round" strokeLinejoin="round" />
        <path d={pathD} fill="none" stroke="#DFB17B" strokeWidth={6 * u} strokeDasharray={`${16 * u} ${12 * u}`} />
      </svg>
      {its.slice(0, 5).map((it, i) => {
        const [cx, cy] = coords[i];
        const ok = kIn(f, itemAt(t, i, 14));
        return (
          <div key={i} style={{ position: "absolute", left: W * cx, top: H * cy, transform: `translate(-50%, -50%) scale(${0.6 + 0.4 * ok})`, opacity: ok,
            background: "#16181F", border: `${4 * u}px solid #FFC23E`, color: "#FFFFFF", borderRadius: 10 * u,
            padding: `${8 * u}px ${18 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 26 * u, whiteSpace: "nowrap" }}>
            {it}
          </div>
        );
      })}
    </div>
  );
};

/** L83: Chiasm mirror-structure diagram linking parallel flanking story rows symmetrically inward to center pivot. */
export const ChiasmMirror: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, its = t.items || ["A · EXILE", "B · PRAYER", "C · DELIVERANCE", "B' · PRAISE", "A' · RETURN"];
  const k = kIn(f, t.frame, 12);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.14, transform: "translateX(-50%)" }}>
        <Title text={t.text || "HEBREW CHIASM"} size={58} u={u} />
      </div>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.56, transform: "translate(-50%, -50%)",
        display: "flex", flexDirection: "column", gap: 16 * u, width: W * 0.68 }}>
        {its.slice(0, 5).map((it, i) => {
          const distCenter = Math.abs(i - 2);
          const indent = (2 - distCenter) * 90 * u;
          const isPivot = i === 2;
          const ok = kIn(f, itemAt(t, i, 12));
          return (
            <div key={i} style={{ marginLeft: indent, marginRight: indent, opacity: ok,
              background: isPivot ? "#EF9D17" : "#181C26", color: isPivot ? "#141414" : "#FFFFFF",
              border: `${4 * u}px solid ${distCenter === 2 ? "#42A5F5" : distCenter === 1 ? "#66BB6A" : "#FFFFFF"}`,
              borderRadius: 12 * u, padding: `${12 * u}px ${26 * u}px`, textAlign: "center",
              fontFamily: TITLE_FONT, fontWeight: 900, fontSize: (isPivot ? 34 : 28) * u,
              boxShadow: `0 ${6 * u}px 16px rgba(0,0,0,0.35)` }}>
              {it}
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** L84: Full-screen warm radial spotlight gradient studio card centering kinetic Concept + large Integer ("POWER 1"). */
export const SpotlightNumeral: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, sp = spring({ frame: f - t.frame, fps, config: { damping: 12, stiffness: 120 } });
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", display: "flex", alignItems: "center", justifyContent: "center", gap: 42 * u,
      background: "radial-gradient(circle at 50% 50%, #D4B85A 0%, #826E2E 58%, #2E2813 100%)" }}>
      <div style={{ transform: `scale(${sp})` }}>
        <Title text={t.text || "PILLAR"} size={118} u={u} tone="gold" />
      </div>
      <div style={{ transform: `scale(${spring({ frame: f - (t.frame + 12), fps, config: { damping: 10, stiffness: 160 } })})`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 190 * u, color: "#FFFFFF",
        textShadow: `0 ${10 * u}px 0 #5C4300, 0 ${20 * u}px 30px rgba(0,0,0,0.5)` }}>
        {t.number ?? 1}
      </div>
    </div>
  );
};

/** L85: Sleek angled-edge chamfered lower-third charcoal bar with color accent stripe hovering right-of-badge. */
export const ChamferTicker: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 12);
  return (
    <div style={{ position: "absolute", left: W * 0.38, bottom: H * 0.08, width: W * 0.56,
      transform: `translateY(${(1 - k) * 32 * u}px)`, opacity: k, pointerEvents: "none" }}>
      <div style={{ clipPath: "polygon(0 0, 96% 0, 100% 100%, 2% 100%)", background: "#14161D",
        borderBottom: `${7 * u}px solid #8E54E9`, padding: `${14 * u}px ${36 * u}px`,
        boxShadow: `0 ${10 * u}px ${24 * u}px rgba(0,0,0,0.5)` }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#FFFFFF" }}>{t.text}</div>
        {t.sub ? <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 22 * u, color: "#B88BFF", marginTop: 2 * u }}>{t.sub}</div> : null}
      </div>
    </div>
  );
};

/** L86: Three carved stone arched doorways across scene; selected option glows vibrant emerald open while rivals stay stone-shut. */
export const TriArchPortal: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, its = t.items || ["VIEW #1", "VIEW #2", "VIEW #3"], active = t.focus ?? 0;
  const kOpen = kIn(f, t.frame + 18, 16);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", display: "flex", alignItems: "center", justifyContent: "center", gap: 46 * u }}>
      {its.slice(0, 3).map((it, i) => {
        const sp = spring({ frame: f - itemAt(t, i, 10), fps, config: { damping: 14, stiffness: 130 } });
        const lit = i === active;
        return (
          <div key={i} style={{ width: 280 * u, height: 420 * u, transform: `scale(${sp})`,
            background: "#C9CECE", border: `${7 * u}px solid #2A2E30`, borderRadius: `${140 * u}px ${140 * u}px 10 * u 10 * u`,
            padding: `${26 * u}px ${22 * u}px 0`, display: "flex", flexDirection: "column", alignItems: "center",
            boxShadow: `0 ${16 * u}px 32px rgba(0,0,0,0.45)` }}>
            <div style={{ background: lit ? "#103E22" : "#141414", color: lit ? "#69F0AE" : "#FFFFFF",
              padding: `${6 * u}px ${16 * u}px`, borderRadius: 8 * u, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 24 * u, marginBottom: 14 * u }}>{it}</div>
            <div style={{ flex: 1, width: "100%", borderRadius: `${110 * u}px ${110 * u}px 0 0`, border: `${5 * u}px solid #2A2E30`, borderBottom: "none",
              background: lit ? `radial-gradient(circle at 50% 50%, rgba(72,255,148,${0.4 + 0.6 * kOpen}), rgba(10,120,62,${0.3 + 0.7 * kOpen}))` : "#6E7478",
              boxShadow: lit ? `0 0 ${38 * u * kOpen}px rgba(72,255,148,0.85)` : "none" }} />
          </div>
        );
      })}
    </div>
  );
};

/** L87: Horizontal framed portrait gallery strip (4 archival portraits/witnesses + sleek black nameplate bars). */
export const ScholarGallery: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, its = t.items || ["WITNESS A", "WITNESS B", "WITNESS C", "WITNESS D"];
  const tints = ["#3A352C", "#2C3540", "#42332D", "#2E3B33"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {t.text ? (
        <div style={{ position: "absolute", left: W * 0.5, top: H * 0.16, transform: "translateX(-50%)" }}>
          <Title text={t.text} size={66} u={u} />
        </div>
      ) : null}
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.54, transform: "translate(-50%, -50%)", display: "flex", gap: 26 * u }}>
        {its.slice(0, 4).map((it, i) => {
          const sp = spring({ frame: f - itemAt(t, i, 12), fps, config: { damping: 14, stiffness: 140 } });
          return (
            <div key={i} style={{ width: 250 * u, padding: 12 * u, background: "#E9DEC7", border: `${6 * u}px solid #4A3921`,
              transform: `scale(${sp})`, boxShadow: `0 ${14 * u}px 28px rgba(0,0,0,0.45)` }}>
              <div style={{ height: 260 * u, background: tints[i % 4], display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
                <div style={{ width: 92 * u, height: 92 * u, borderRadius: "50%", background: "#D5CCB8", border: `${4 * u}px solid #141414`, marginBottom: 14 * u }} />
                <div style={{ width: 150 * u, height: 84 * u, borderRadius: `${70 * u}px ${70 * u}px 0 0`, background: "#D5CCB8", border: `${4 * u}px solid #141414` }} />
              </div>
              <div style={{ marginTop: 10 * u, background: "#141414", color: "#FFFFFF", fontFamily: TITLE_FONT, fontWeight: 900,
                fontSize: 22 * u, textAlign: "center", padding: `${6 * u}px 4 * u` }}>{it}</div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** L88: Pitch-black starry void centering 2-tone thesis title surrounded radially by 5 circular thematic icon badges. */
export const OrbitalCore: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080, its = t.items || ["HISTORY", "SCIENCE", "SCRIPTURE", "CONTEXT", "FAITH"];
  const cx = W * 0.5, cy = H * 0.50, rx = W * 0.30, ry = H * 0.28;
  const rot = (f - t.frame) * 0.008;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: cx, top: cy, transform: "translate(-50%, -50%)", textAlign: "center" }}>
        <Title text={t.text || "CORE [THESIS]"} size={74} u={u} />
      </div>
      {its.slice(0, 5).map((it, i) => {
        const a = (i / 5) * Math.PI * 2 - Math.PI / 2 + rot;
        const x = cx + Math.cos(a) * rx, y = cy + Math.sin(a) * ry;
        const sp = spring({ frame: f - itemAt(t, i, 10), fps, config: { damping: 13, stiffness: 145 } });
        return (
          <div key={i} style={{ position: "absolute", left: x, top: y, transform: `translate(-50%, -50%) scale(${sp})`,
            padding: `${14 * u}px ${24 * u}px`, borderRadius: 40 * u, background: "#141824",
            border: `${4 * u}px solid #EF9D17`, boxShadow: `0 0 ${18 * u}px rgba(239,157,23,0.45)`,
            fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#FFFFFF", whiteSpace: "nowrap" }}>
            {it}
          </div>
        );
      })}
    </div>
  );
};

/** L89: Tall sharp white-trimmed pitch-black vertical right panel revealing stacked rows with active-row sharpness focus. */
export const DarkChecklistPanel: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 12), its = t.items || ["POINT 1", "POINT 2", "POINT 3", "POINT 4", "POINT 5"];
  const activeIdx = Math.min(its.length - 1, Math.floor(Math.max(0, f - t.frame - 10) / 48));
  return (
    <div style={{ position: "absolute", right: W * 0.04, top: H * 0.14, width: W * 0.42, height: H * 0.72,
      transform: `translateX(${(1 - k) * 90 * u}px)`, opacity: k, pointerEvents: "none",
      background: "#0B0C10", border: `${5 * u}px solid #FFFFFF`, boxShadow: `0 ${18 * u}px 36px rgba(0,0,0,0.6)`,
      padding: `${26 * u}px ${28 * u}px`, display: "flex", flexDirection: "column", justifyContent: "space-between" }}>
      {t.text ? <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#FFC23E", borderBottom: `${2 * u}px solid rgba(255,255,255,0.22)`, paddingBottom: 10 * u }}>{t.text}</div> : null}
      {its.slice(0, 5).map((it, i) => {
        const sharp = i <= activeIdx;
        return (
          <div key={i} style={{ fontFamily: TITLE_FONT, fontWeight: 800, fontSize: 28 * u,
            color: i === activeIdx ? "#FFFFFF" : sharp ? "rgba(255,255,255,0.72)" : "rgba(255,255,255,0.35)",
            filter: sharp ? "none" : `blur(${5 * u}px)`,
            background: i === activeIdx ? "rgba(239,157,23,0.18)" : "transparent",
            padding: `${10 * u}px ${14 * u}px`, borderRadius: 8 * u }}>
            {i + 1}. {it}
          </div>
        );
      })}
    </div>
  );
};

/** L90: Converging translucent Venn circles ("PHYSICAL + SPIRITUAL") + gradient book-shelf bar + foreground rising flame accent. */
export const VennShelfMontage: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080, k = kIn(f, t.frame, 20), its = t.items || ["PHYSICAL REALM", "SPIRITUAL REALM"];
  const shift = interpolate(f - t.frame, [0, 50], [0, W * 0.08], { ...clamp, easing: ease3 });
  const shelf = ["GOSPELS", "ACTS", "PAUL'S LETTERS", "OTHER", "REV"];
  const cols = ["#26A69A", "#42A5F5", "#7E57C2", "#EC407A", "#EF5350"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", opacity: k }}>
      <div style={{ position: "absolute", left: W * 0.34 + shift, top: H * 0.36, width: 320 * u, height: 320 * u, borderRadius: "50%",
        transform: "translate(-50%, -50%)", background: "rgba(67,206,102,0.52)", border: `${5 * u}px solid #FFFFFF`,
        display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center",
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#FFFFFF", mixBlendMode: "screen" }}>
        {its[0]}
      </div>
      <div style={{ position: "absolute", left: W * 0.66 - shift, top: H * 0.36, width: 320 * u, height: 320 * u, borderRadius: "50%",
        transform: "translate(-50%, -50%)", background: "rgba(255,193,59,0.52)", border: `${5 * u}px solid #FFFFFF`,
        display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center",
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#FFFFFF", mixBlendMode: "screen" }}>
        {its[1]}
      </div>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.72, transform: "translate(-50%, -50%)",
        width: W * 0.72, height: 74 * u, borderRadius: 14 * u, overflow: "hidden", display: "flex",
        border: `${4 * u}px solid #FFFFFF`, boxShadow: `0 ${10 * u}px 28px rgba(0,0,0,0.5)` }}>
        {shelf.map((s, i) => (
          <div key={i} style={{ flex: i === 2 ? 2.2 : 1, background: cols[i], display: "flex", alignItems: "center", justifyContent: "center",
            fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FFFFFF", borderRight: i < 4 ? `${3 * u}px solid rgba(255,255,255,0.6)` : "none" }}>
            {s}
          </div>
        ))}
      </div>
      {t.text ? (
        <div style={{ position: "absolute", left: W * 0.5, top: H * 0.12, transform: "translateX(-50%)" }}>
          <Title text={t.text} size={58} u={u} />
        </div>
      ) : null}
    </div>
  );
};
