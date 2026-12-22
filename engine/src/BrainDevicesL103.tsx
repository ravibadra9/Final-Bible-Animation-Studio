/** L103-L118 Editor's Brain custom visual devices extracted from 45 complete full-video #51-#100 @bible.animations studies (788.2 min). */
import React from "react";
import { spring } from "remotion";
import { interpolate } from "./safe";
import type { TextBlock } from "./types";
import { BODY_FONT, HAND_FONT, TITLE_FONT } from "./fonts";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease3 = (x: number) => 1 - Math.pow(1 - x, 3);
type P = { t: TextBlock; f: number; fps: number; W: number; H: number };
const kIn = (f: number, at: number, len = 10) => interpolate(f - at, [0, len], [0, 1], { ...clamp, easing: ease3 });
const itemAt = (t: TextBlock, i: number, step = 18) => t.itemFrames?.[i] ?? t.frame + 6 + i * step;

/** L103: Stepped right-to-left chapter bar staircase zooming into active verse notes + blinking typewriter caret. */
export const ChapterStaircase: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const bars = [
    { ch: 6, v: "24v", h: 120 }, { ch: 5, v: "33v", h: 165 }, { ch: 4, v: "32v", h: 195 },
    { ch: 3, v: "21v", h: 225 }, { ch: 2, v: "22v", h: 255 }, { ch: 1, v: "23v", h: 295 },
  ];
  const zoomK = kIn(f, t.frame + 95, 22);
  const caretOn = Math.floor(f / 10) % 2 === 0;
  const typed = "MAPPING OUT".slice(0, Math.min(11, Math.floor(rel / 4) + 1));
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.54, top: H * 0.14, transform: "translateX(-50%)",
        background: "rgba(9, 17, 29, 0.88)", border: `${3 * u}px solid #2EC4B6`, borderRadius: 12 * u,
        padding: `${10 * u}px ${26 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, color: "#FFFFFF" }}>
        {typed}<span style={{ opacity: caretOn ? 1 : 0, color: "#38D6FF" }}>|</span>
      </div>
      <div style={{ position: "absolute", left: W * 0.30, right: W * 0.06, bottom: H * 0.12, height: 390 * u,
        transform: `scale(${1 + 0.18 * zoomK}) translateX(${-zoomK * 55 * u}px)`, transformOrigin: "right bottom",
        display: "flex", alignItems: "flex-end", gap: 16 * u }}>
        {bars.map((b, i) => {
          const sp = spring({ frame: rel - i * 10, fps, config: { damping: 14, stiffness: 130 } });
          const active = i >= 3 && zoomK > 0.3;
          return (
            <div key={b.ch} style={{ flex: 1, height: b.h * u * Math.max(0.01, sp), opacity: Math.min(1, sp * 1.4),
              background: active ? "#14B8A6" : "#0F766E", border: `${4 * u}px solid ${active ? "#99F6E4" : "#115E59"}`,
              borderRadius: `${14 * u}px ${14 * u}px ${8 * u}px ${8 * u}px`, padding: 12 * u,
              display: "flex", flexDirection: "column", justifyContent: "space-between", alignItems: "center",
              boxShadow: active ? `0 0 ${26 * u}px rgba(20,184,166,0.55)` : "0 8px 18px rgba(0,0,0,0.4)" }}>
              <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, color: "#FFFFFF" }}>{b.ch}</div>
              <div style={{ fontFamily: BODY_FONT, fontWeight: 800, fontSize: 18 * u, color: "#CCFBF1" }}>{b.v}</div>
            </div>
          );
        })}
      </div>
      {zoomK > 0.25 ? (
        <div style={{ position: "absolute", right: W * 0.08, bottom: H * 0.56, opacity: zoomK,
          background: "#042F2E", border: `${3 * u}px solid #2DD4BF`, borderRadius: 14 * u, padding: `${12 * u}px ${22 * u}px`,
          fontFamily: BODY_FONT, fontWeight: 800, fontSize: 22 * u, color: "#F0FDFA" }}>
          CH 1 · Adopted In Christ · Unified!
        </div>
      ) : null}
    </div>
  );
};

/** L104: Giant finger dwarf ratio + red X miracle cross-out + violet Faith Fact pill + rhythmic 1.2s frame flash. */
export const GiantFingerMiracles: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const kPill = kIn(f, t.frame + 14, 12);
  const miracles = ["RED SEA PARTED", "BURNING BUSH", "THREE BEASTS", "MANNA BREAD"];
  const mIdx = Math.min(3, Math.floor(Math.max(0, rel - 45) / 48));
  const mCols = ["#0EA5E9", "#F97316", "#EF4444", "#EAB308"];
  const showX = rel >= 65 && rel <= 155;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.50, top: H * 0.14, transform: "translateX(-50%)", opacity: kPill,
        background: "linear-gradient(135deg, #6D28D9, #A21CAF)", border: `${3 * u}px solid #F5D0FE`, borderRadius: 999,
        padding: `${10 * u}px ${30 * u}px`, boxShadow: `0 0 ${32 * u}px rgba(168,85,247,0.6)`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#FFFFFF" }}>
        {t.text || "FAITH FACT #1"}
      </div>
      {rel >= 45 ? (
        <div key={mIdx} style={{ position: "absolute", left: W * 0.06, bottom: H * 0.14, width: 410 * u,
          background: "rgba(15, 23, 42, 0.92)", border: `${5 * u}px solid ${mCols[mIdx]}`, borderRadius: 16 * u,
          padding: `${18 * u}px ${22 * u}px`,
          transform: `scale(${spring({ frame: rel - 45 - mIdx * 48, fps, config: { damping: 12, stiffness: 150 } })})` }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u, color: mCols[mIdx] }}>MIRACLE FLASH 0{mIdx + 1}</div>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#FFFFFF", marginTop: 4 * u }}>{miracles[mIdx]}</div>
        </div>
      ) : null}
      {showX ? (
        <svg width={W} height={H} style={{ position: "absolute", opacity: kIn(f, t.frame + 65, 8) * 0.85 }}>
          <line x1={W * 0.38} y1={H * 0.34} x2={W * 0.62} y2={H * 0.78} stroke="#DC2626" strokeWidth={24 * u} strokeLinecap="round" />
          <line x1={W * 0.62} y1={H * 0.34} x2={W * 0.38} y2={H * 0.78} stroke="#DC2626" strokeWidth={24 * u} strokeLinecap="round" />
        </svg>
      ) : null}
    </div>
  );
};

/** L105: Covenant handshake strength morph badges + neon crowd bubble + symmetric 2-column scripture flank. */
export const HandshakeAngelFlank: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const kSpeech = kIn(f, t.frame + 35, 12);
  const kFlank = kIn(f, t.frame + 75, 14);
  const chips = ["1. COVENANT", "2. BLESSING", "3. STRENGTH"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.06, top: H * 0.16, display: "flex", gap: 12 * u }}>
        {chips.map((c, i) => {
          const sp = spring({ frame: rel - i * 16, fps, config: { damping: 13, stiffness: 140 } });
          return (
            <div key={c} style={{ transform: `scale(${sp})`, background: "rgba(15,23,42,0.92)", border: `${3 * u}px solid #F59E0B`,
              borderRadius: 12 * u, padding: `${8 * u}px ${16 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 19 * u, color: "#FDE68A" }}>
              {c}
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", right: W * 0.06, top: H * 0.15, opacity: kSpeech,
        background: "#0284C7", border: `${4 * u}px solid #FFFFFF`, borderRadius: 20 * u, padding: `${10 * u}px ${22 * u}px`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FFFFFF", boxShadow: "0 10px 22px rgba(0,0,0,0.4)" }}>
        {t.text || "REPENT AND WORSHIP GOD!"}
      </div>
      <div style={{ position: "absolute", left: W * 0.34, top: H * 0.36, width: 250 * u, opacity: kFlank,
        background: "rgba(11, 17, 30, 0.88)", border: `${2 * u}px solid #93C5FD`, borderRadius: 14 * u, padding: 16 * u,
        fontFamily: BODY_FONT, fontWeight: 700, fontSize: 18 * u, color: "#E2E8F0", lineHeight: 1.3 }}>
        “They shall drink of the wine of God's righteous wrath...”
      </div>
      <div style={{ position: "absolute", right: W * 0.05, top: H * 0.36, width: 250 * u, opacity: kFlank,
        background: "rgba(11, 17, 30, 0.88)", border: `${2 * u}px solid #93C5FD`, borderRadius: 14 * u, padding: 16 * u,
        fontFamily: BODY_FONT, fontWeight: 700, fontSize: 18 * u, color: "#E2E8F0", lineHeight: 1.3 }}>
        “...tormented with fire in the presence of holy angels.”
      </div>
    </div>
  );
};

/** L106: 4-backdrop rapid color tint flip behind steady hero + sharp 65% dimmed center-word lock. */
export const DimWordSwarm: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const wIdx = Math.min(3, Math.floor(rel / 42));
  const tints = ["rgba(14,165,233,0.22)", "rgba(245,158,11,0.28)", "rgba(16,185,129,0.24)", "rgba(0,0,0,0.68)"];
  const places = ["EGYPT PILLARS", "TURQUOISE SEA", "DESERT GATE", "DIM VERDICT"];
  const words = ["PERISH", "PERISH", "PERISHED", "PERISHING"];
  const showWord = rel >= 60;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", background: tints[wIdx] }}>
      <div style={{ position: "absolute", right: W * 0.06, top: H * 0.14, background: "rgba(15,23,42,0.9)",
        border: `${3 * u}px solid #FACC15`, borderRadius: 12 * u, padding: `${8 * u}px ${18 * u}px`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 20 * u, color: "#FDE047" }}>
        BACKDROP {wIdx + 1}/4 · {places[wIdx]}
      </div>
      {showWord ? (
        <div style={{ position: "absolute", left: W * 0.50, top: H * 0.50, transform: "translate(-50%, -50%)",
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 112 * u, letterSpacing: 6 * u, color: "#FFFFFF",
          textShadow: "0 8px 34px rgba(0,0,0,0.92)" }}>
          {words[wIdx]}
        </div>
      ) : null}
    </div>
  );
};

/** L107: Dotted animated route trace with moving dot across vintage map + locked bottom-left Acts citation. */
export const MapWalkCitation: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const prog = interpolate(rel, [15, 220], [0, 1], clamp);
  const cities = [
    { name: "TROAS", x: 0.28, y: 0.62 },
    { name: "PHILIPPI", x: 0.42, y: 0.34 },
    { name: "BEREA", x: 0.56, y: 0.48 },
    { name: "ATHENS", x: 0.68, y: 0.72 },
  ];
  const cite = prog < 0.35 ? "Acts 16:6–12" : prog < 0.72 ? (t.text || "Acts 16:13–24") : "Acts 17:16–34";
  const cur = Math.min(2, Math.floor(prog * 3));
  const segT = prog * 3 - cur;
  const px = cities[cur].x + (cities[cur + 1].x - cities[cur].x) * Math.min(1, segT);
  const py = cities[cur].y + (cities[cur + 1].y - cities[cur].y) * Math.min(1, segT);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <polyline points={cities.map((c) => `${W * c.x},${H * c.y}`).join(" ")}
          fill="none" stroke="#FFFFFF" strokeWidth={7 * u} strokeDasharray={`${16 * u} ${10 * u}`} opacity={0.88} />
        <circle cx={W * px} cy={H * py} r={16 * u} fill="#F97316" stroke="#FFFFFF" strokeWidth={5 * u} />
      </svg>
      {cities.map((c) => (
        <div key={c.name} style={{ position: "absolute", left: W * c.x, top: H * c.y - 36 * u, transform: "translateX(-50%)",
          background: "#0F172A", border: `${2 * u}px solid #FDE047`, borderRadius: 8 * u, padding: `${3 * u}px ${10 * u}px`,
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 17 * u, color: "#FFFFFF" }}>{c.name}</div>
      ))}
      <div style={{ position: "absolute", left: W * 0.04, bottom: H * 0.14, background: "rgba(15,23,42,0.92)",
        borderLeft: `${7 * u}px solid #F97316`, borderRadius: 10 * u, padding: `${10 * u}px ${22 * u}px`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#FDE68A" }}>
        {cite}
      </div>
    </div>
  );
};

/** L108: Endless teal whiteboard canvas pan-and-zoom flight + wide finale with 2-stage Sanctification slope. */
export const WhiteboardFlight: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const kPan = interpolate(rel, [20, 120, 220], [0, 1, 0], clamp);
  const sc = 1.08 - 0.08 * interpolate(rel, [130, 210], [0, 1], clamp);
  const tx = -kPan * 42 * u;
  const bullets = t.items?.slice(0, 3) || ["Scriptural Pattern", "Confirmed by History", "Restored Promise"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", background: "rgba(10, 92, 86, 0.45)", overflow: "hidden" }}>
      <div style={{ position: "absolute", left: W * 0.08, right: W * 0.08, top: H * 0.16, bottom: H * 0.14,
        transform: `translateX(${tx}px) scale(${sc})`, transformOrigin: "50% 50%",
        display: "grid", gridTemplateColumns: "1fr 1fr", gap: 28 * u }}>
        <div style={{ background: "rgba(204, 251, 241, 0.95)", border: `${5 * u}px solid #134E4A`, borderRadius: 20 * u, padding: 28 * u,
          display: "flex", flexDirection: "column", justifyContent: "space-between", boxShadow: "0 16px 34px rgba(0,0,0,0.35)" }}>
          <div>
            <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#134E4A" }}>{t.text || "KEY STUDY POINT"}</div>
            <div style={{ fontFamily: HAND_FONT, fontWeight: 700, fontSize: 26 * u, color: "#0F766E", marginTop: 10 * u }}>
              {t.sub || "Biblical Evidence Board"}
            </div>
          </div>
          <div style={{ display: "flex", flexDirection: "column", gap: 10 * u }}>
            {bullets.map((b) => (
              <div key={b} style={{ background: "#99F6E4", borderRadius: 10 * u, padding: `${8 * u}px ${14 * u}px`,
                fontFamily: BODY_FONT, fontWeight: 800, fontSize: 20 * u, color: "#042F2E" }}>• {b}</div>
            ))}
          </div>
        </div>
        <div style={{ background: "rgba(254, 243, 199, 0.96)", border: `${5 * u}px solid #78350F`, borderRadius: 20 * u, padding: 28 * u,
          display: "flex", flexDirection: "column", justifyContent: "space-between", boxShadow: "0 16px 34px rgba(0,0,0,0.35)" }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#78350F" }}>{t.ref || "PROGRESSION CURVE"}</div>
          <svg width={560 * u} height={260 * u}>
            <line x1={20 * u} y1={220 * u} x2={520 * u} y2={220 * u} stroke="#92400E" strokeWidth={4 * u} />
            <polyline points={`${30 * u},${210 * u} ${270 * u},${135 * u} ${500 * u},${38 * u}`}
              fill="none" stroke="#D97706" strokeWidth={10 * u} strokeLinecap="round" />
            <circle cx={30 * u} cy={210 * u} r={10 * u} fill="#B45309" />
            <circle cx={500 * u} cy={38 * u} r={12 * u} fill="#16A34A" />
            <text x={30 * u} y={248 * u} fontSize={22 * u} fontWeight="bold" fill="#78350F">{t.defs?.[0] || "Start"}</text>
            <text x={340 * u} y={28 * u} fontSize={22 * u} fontWeight="bold" fill="#78350F">{t.defs?.[1] || "Fulfillment"}</text>
          </svg>
        </div>
      </div>
    </div>
  );
};

/** L109: Rose-copper monochrome glow halo behind transfigured trio + dual event split chips. */
export const RoseMonoSpiritTrio: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const k = kIn(f, t.frame + 10, 14);
  const pulse = 1 + 0.04 * Math.sin(f / 10);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none",
      background: "radial-gradient(circle at 52% 45%, rgba(255,255,255,0.16), rgba(153,27,27,0.38) 60%, rgba(24,8,8,0.72))" }}>
      <div style={{ position: "absolute", left: W * 0.52, top: H * 0.52, width: 520 * u, height: 520 * u,
        transform: `translate(-50%, -50%) scale(${pulse})`, borderRadius: "50%", opacity: k * 0.72,
        background: "radial-gradient(circle, rgba(255,255,255,0.82) 0%, rgba(254,226,226,0.22) 55%, rgba(0,0,0,0) 75%)" }} />
      <div style={{ position: "absolute", left: W * 0.08, top: H * 0.16, opacity: k, background: "#0F172A",
        border: `${3 * u}px solid #FDE047`, borderRadius: 12 * u, padding: `${10 * u}px ${20 * u}px`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FFFFFF" }}>JOHN'S BAPTISM</div>
      <div style={{ position: "absolute", right: W * 0.08, top: H * 0.16, opacity: k, background: "#0F172A",
        border: `${3 * u}px solid #38BDF8`, borderRadius: 12 * u, padding: `${10 * u}px ${20 * u}px`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FFFFFF" }}>TRANSFIGURATION</div>
      <div style={{ position: "absolute", left: W * 0.04, bottom: H * 0.14, opacity: k, fontFamily: TITLE_FONT, fontWeight: 900,
        fontSize: 24 * u, color: "#FECACA" }}>{t.text || "MATT 16:24–28"}</div>
    </div>
  );
};

/** L110: 4-quadrant Roman watch radial grid transitioning cleanly to braided typology hexagons. */
export const WatchQuadBraid: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const braidMode = rel >= 115;
  const watches = t.items?.slice(0, 4) || ["STAGE 1", "STAGE 2", "STAGE 3", "STAGE 4"];
  const hexPairs = [
    { a: t.defs?.[0] || "BEFORE", b: t.text || "EARLIER PATTERN" },
    { a: t.defs?.[1] || "AFTER", b: t.sub || "LATER FULFILLMENT" },
  ];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {!braidMode ? (
        <div style={{ position: "absolute", inset: `${110 * u}px ${90 * u}px ${105 * u}px`, display: "grid",
          gridTemplateColumns: "1fr 1fr", gridTemplateRows: "1fr 1fr", gap: 18 * u }}>
          {watches.map((w, i) => (
            <div key={w} style={{ background: i === 3 ? "rgba(245,158,11,0.34)" : "rgba(15,23,42,0.82)",
              border: `${3 * u}px solid ${i === 3 ? "#FBBF24" : "#38BDF8"}`, borderRadius: 18 * u,
              display: "flex", alignItems: "center", justifyContent: "center", padding: 18 * u,
              fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 26 * u, color: "#FFFFFF",
              transform: `scale(${spring({ frame: rel - i * 10, fps, config: { damping: 14, stiffness: 135 } })})` }}>{w}</div>
          ))}
        </div>
      ) : (
        <div style={{ position: "absolute", left: W * 0.5, top: H * 0.5, transform: "translate(-50%, -50%)",
          display: "flex", alignItems: "center", gap: 24 * u }}>
          {hexPairs.map((h, i) => (
            <React.Fragment key={i}>
              <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 12 * u }}>
                <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FACC15" }}>{h.a}</div>
                <div style={{ width: 290 * u, height: 250 * u, background: "#0F172A",
                  clipPath: "polygon(50% 0%,100% 25%,100% 75%,50% 100%,0% 75%,0% 25%)",
                  boxShadow: `inset 0 0 0 ${8 * u}px #2DD4BF`, display: "flex", alignItems: "center", justifyContent: "center",
                  padding: 32 * u, textAlign: "center", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 23 * u, color: "#FFFFFF" }}>{h.b}</div>
              </div>
              {i === 0 ? (
                <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 6 * u }}>
                  <svg width={130 * u} height={46 * u}>
                    <path d={`M ${4 * u} ${14 * u} Q ${65 * u} ${38 * u} ${126 * u} ${14 * u}`} fill="none" stroke="#2DD4BF" strokeWidth={7 * u} strokeLinecap="round" />
                    <path d={`M ${4 * u} ${32 * u} Q ${65 * u} ${8 * u} ${126 * u} ${32 * u}`} fill="none" stroke="#FACC15" strokeWidth={7 * u} strokeLinecap="round" />
                  </svg>
                  <span style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u, color: "#2DD4BF" }}>TYPOLOGY LINK</span>
                </div>
              ) : null}
            </React.Fragment>
          ))}
        </div>
      )}
    </div>
  );
};

/** L111: Sliding green-beveled parable catalogue cards + crisp pure white editorial reaction beat. */
export const ParableCrossParade: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const cards = t.items?.slice(0, 4) || ["VERSE 01", "VERSE 02", "VERSE 03", "VERSE 04"];
  const idx = Math.min(cards.length - 1, Math.floor(rel / 60));
  const whiteBeat = rel >= 180;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {!whiteBeat ? (
        <div key={idx} style={{ position: "absolute", left: W * 0.38, top: H * 0.25, width: 560 * u,
          background: "#16A34A", border: `${8 * u}px solid #14532D`, borderRadius: 24 * u, padding: 26 * u,
          boxShadow: "0 20px 44px rgba(0,0,0,0.45)",
          transform: `scale(${spring({ frame: rel - idx * 60, fps, config: { damping: 14, stiffness: 135 } })})` }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u, color: "#DCFCE7" }}>{t.sub || `SCRIPTURE CONNECTION 0${idx + 1}`}</div>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, color: "#FFFFFF", marginTop: 8 * u }}>{cards[idx]}</div>
          <div style={{ marginTop: 18 * u, height: 150 * u, borderRadius: 14 * u, background: "#F0FDF4",
            display: "flex", alignItems: "center", justifyContent: "center",
            fontFamily: HAND_FONT, fontWeight: 700, fontSize: 30 * u, color: "#14532D", padding: 14 * u, textAlign: "center" }}>
            {t.defs?.[idx] || t.ref || "Covenant Thread"}
          </div>
        </div>
      ) : (
        <div style={{ position: "absolute", inset: 0, background: "rgba(255,255,255,0.92)", display: "flex", alignItems: "center", justifyContent: "center" }}>
          <div style={{ textAlign: "center", fontFamily: BODY_FONT, fontWeight: 900, fontSize: 48 * u, color: "#111827", width: "78%" }}>
            {t.text || "Every thread connects in Christ."}
          </div>
        </div>
      )}
    </div>
  );
};

/** L112: Sharp center divider pitting Christ vs counterfeit -> 4 glowing dark circular hologram pedestals. */
export const CenterDuelPedestals: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const stageMode = rel >= 145;
  const peds = t.defs?.slice(0, 4) || ["STEP 1", "STEP 2", "STEP 3", "OUTCOME"];
  const sideA = t.items?.[0] || "SIDE A";
  const sideB = t.items?.[1] || "SIDE B";
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {!stageMode ? (
        <>
          <div style={{ position: "absolute", left: "50%", top: H * 0.14, bottom: H * 0.14, width: 6 * u, background: "#FFFFFF" }} />
          <div style={{ position: "absolute", left: W * 0.14, top: H * 0.14, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, color: "#FFFFFF" }}>{sideA}</div>
          <div style={{ position: "absolute", right: W * 0.14, top: H * 0.14, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, color: "#FCA5A5" }}>{sideB}</div>
          <div style={{ position: "absolute", left: W * 0.25, top: H * 0.30, transform: "translateX(-50%)", background: "rgba(15,23,42,0.85)",
            padding: 16 * u, borderRadius: 12 * u, fontFamily: BODY_FONT, fontWeight: 700, fontSize: 22 * u, color: "#E2E8F0" }}>
            {t.sub || "First Claim"}
          </div>
          <div style={{ position: "absolute", left: W * 0.75, top: H * 0.30, transform: "translateX(-50%)", background: "rgba(69,10,10,0.88)",
            padding: 16 * u, borderRadius: 12 * u, fontFamily: BODY_FONT, fontWeight: 700, fontSize: 22 * u, color: "#FECACA" }}>
            {t.text || "Opposing Reality"}
          </div>
        </>
      ) : (
        <div style={{ position: "absolute", left: W * 0.08, right: W * 0.08, bottom: H * 0.16, display: "flex", gap: 22 * u }}>
          {peds.map((p, i) => (
            <div key={p} style={{ flex: 1, transform: `scale(${spring({ frame: rel - 145 - i * 5, fps, config: { damping: 14, stiffness: 155 } })})`,
              background: "rgba(9,13,22,0.92)", border: `${3 * u}px solid #F8FAFC`, borderRadius: 999,
              padding: `${24 * u}px ${16 * u}px`, textAlign: "center", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 20 * u, color: "#FFFFFF",
              boxShadow: `0 ${14 * u}px ${30 * u}px rgba(255,255,255,0.18)` }}>{p}</div>
          ))}
        </div>
      )}
    </div>
  );
};

/** L113: Warm overhead spotlight caption beside sacks -> dual amber-vs-gold frequency duel cards. */
export const SpotlightFreqDuel: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const kCard = kIn(f, t.frame + 40, 14);
  const kSub = kIn(f, t.frame + 16, 12);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.18, top: H * 0.22, opacity: kSub, fontFamily: BODY_FONT, fontWeight: 800,
        fontSize: 28 * u, color: "#FDE68A" }}>“I’m gonna have to say NO.”</div>
      <div style={{ position: "absolute", right: W * 0.06, top: H * 0.16, bottom: H * 0.14, width: W * 0.48, opacity: kCard,
        display: "flex", borderRadius: 20 * u, overflow: "hidden", border: `${4 * u}px solid #FFFFFF` }}>
        <div style={{ flex: 1, background: "linear-gradient(180deg, #78350F, #1E1404)", padding: 28 * u,
          display: "flex", flexDirection: "column", justifyContent: "center", alignItems: "center", textAlign: "center" }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 40 * u, color: "#FDE047" }}>FEAR GOD</div>
          <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 22 * u, color: "#FEF3C7", marginTop: 10 * u }}>(10 TIMES IN BIBLE)</div>
        </div>
        <div style={{ flex: 1, background: "linear-gradient(180deg, #FACC15, #D97706)", padding: 28 * u,
          display: "flex", flexDirection: "column", justifyContent: "center", alignItems: "center", textAlign: "center" }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 38 * u, color: "#1E1404" }}>DON'T BE AFRAID</div>
          <div style={{ fontFamily: BODY_FONT, fontWeight: 800, fontSize: 22 * u, color: "#451A03", marginTop: 10 * u }}>(70+ TIMES IN BIBLE)</div>
        </div>
      </div>
    </div>
  );
};

/** L114: Left 1-10 Commandments strikeout arrow -> top branching lightning doctrine questions framing twin shields. */
export const StrikeShieldsLightning: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const kList = kIn(f, t.frame + 8, 12);
  const kBolt = kIn(f, t.frame + 55, 14);
  const cmds = ["1. No other Gods", "2. No Idols", "3. No Blasphemy", "4. Keep Sabbath", "5. Honor Parents", "6. No Murder"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.04, top: H * 0.22, width: 320 * u, opacity: kList,
        background: "rgba(11,17,30,0.92)", border: `${3 * u}px solid #94A3B8`, borderRadius: 14 * u, padding: 18 * u }}>
        {cmds.map((c, i) => (
          <div key={c} style={{ fontFamily: BODY_FONT, fontWeight: 800, fontSize: 19 * u, color: i === 2 ? "#FCA5A5" : "#F8FAFC", padding: `${3 * u}px 0` }}>{c}</div>
        ))}
        <div style={{ marginTop: 10 * u, background: "#7F1D1D", padding: `${5 * u}px ${12 * u}px`, borderRadius: 8 * u,
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 20 * u, color: "#FFFFFF", textDecoration: "line-through" }}>UNFORGIVABLE!</div>
      </div>
      <div style={{ position: "absolute", left: W * 0.34, top: H * 0.16, opacity: kBolt, fontFamily: TITLE_FONT, fontWeight: 900,
        fontSize: 24 * u, color: "#FCA5A5" }}>ARE WE PREDETERMINED?</div>
      <div style={{ position: "absolute", right: W * 0.06, top: H * 0.16, opacity: kBolt, fontFamily: TITLE_FONT, fontWeight: 900,
        fontSize: 24 * u, color: "#67E8F9" }}>DO PEOPLE HAVE FREE WILL?</div>
    </div>
  );
};

/** L115: Golden retention progress ribbon + dashed 16-mile dotted arc + right vertical 9:16 Shorts embed card. */
export const RetentionDistanceShorts: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const fillPct = interpolate(rel, [0, 270], [8, 98], clamp);
  const kShorts = kIn(f, t.frame + 35, 14);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <path d={`M ${W * 0.16} ${H * 0.56} Q ${W * 0.38} ${H * 0.36} ${W * 0.58} ${H * 0.56}`}
          fill="none" stroke="#FFFFFF" strokeWidth={7 * u} strokeDasharray={`${14 * u} ${10 * u}`} />
        <circle cx={W * 0.16} cy={H * 0.56} r={12 * u} fill="#FFFFFF" />
        <circle cx={W * 0.58} cy={H * 0.56} r={12 * u} fill="#FACC15" />
      </svg>
      <div style={{ position: "absolute", left: W * 0.37, top: H * 0.34, transform: "translateX(-50%)",
        background: "#0F172A", border: `${3 * u}px solid #FACC15`, borderRadius: 12 * u, padding: `${8 * u}px ${20 * u}px`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 24 * u, color: "#FACC15" }}>{t.text || "16 MILES · MT CARMEL TO JEZREEL"}</div>
      <div style={{ position: "absolute", right: W * 0.06, top: H * 0.18, width: 280 * u, height: 490 * u, opacity: kShorts,
        background: "#0F172A", border: `${6 * u}px solid #FFFFFF`, borderRadius: 24 * u, padding: 18 * u,
        display: "flex", flexDirection: "column", justifyContent: "space-between", boxShadow: "0 18px 36px rgba(0,0,0,0.45)" }}>
        <div style={{ background: "#EF4444", color: "#FFFFFF", alignSelf: "flex-start", padding: `${4 * u}px ${12 * u}px`, borderRadius: 999,
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u }}>{t.sub || "SCRIPTURE LINK"}</div>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#FFFFFF", textAlign: "center" }}>{t.ref || t.text || "KEY VERSE"}</div>
        <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 18 * u, color: "#CBD5E1", textAlign: "center" }}>{t.items?.[0] || "Story Connection"}</div>
      </div>
      <div style={{ position: "absolute", left: W * 0.06, right: W * 0.06, bottom: H * 0.07, height: 18 * u,
        background: "rgba(15,23,42,0.7)", borderRadius: 999, border: `${2 * u}px solid #475569`, overflow: "hidden" }}>
        <div style={{ width: `${fillPct}%`, height: "100%", background: "linear-gradient(90deg, #F59E0B, #FACC15)" }} />
      </div>
    </div>
  );
};

/** L116: Blue primary Hebrew parchment block emerging above Mishnah + 7 radiating orange-rimmed virtue chips. */
export const HebrewVirtueHalo: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const kHeb = kIn(f, t.frame + 12, 14);
  const virtues = ["HUMILITY", "DEPENDANCE", "BOWING", "SUBMISSION", "NARROW", "LOSS", "DIFFICULTY"];
  const angs = [-120, -70, -25, 25, 70, 120, 170];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.06, top: H * 0.16, width: 410 * u, opacity: kHeb,
        transform: `translateY(${(1 - kHeb) * 28 * u}px)`, background: "#0F172A", border: `${4 * u}px solid #38BDF8`,
        borderRadius: 14 * u, padding: 20 * u, boxShadow: "0 16px 32px rgba(0,0,0,0.45)" }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 17 * u, color: "#38BDF8", marginBottom: 8 * u }}>MISHNAH · JEWISH ORAL LAW</div>
        <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 24 * u, color: "#E0F2FE", direction: "rtl", textAlign: "right", lineHeight: 1.4 }}>
          אין מגדלין בהמה דקה בארץ ישראל אלא בחורשין
        </div>
      </div>
      <div style={{ position: "absolute", left: W * 0.68, top: H * 0.52 }}>
        <div style={{ transform: "translate(-50%, -50%)", background: "#F59E0B", border: `${4 * u}px solid #FFFFFF`,
          borderRadius: 14 * u, padding: `${12 * u}px ${28 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 38 * u, color: "#141414" }}>
          {t.text || "IMPOSSIBLE?"}
        </div>
        {virtues.map((v, i) => {
          const rad = (angs[i] * Math.PI) / 180;
          const sp = spring({ frame: rel - 20 - i * 8, fps, config: { damping: 12, stiffness: 135 } });
          const dx = Math.cos(rad) * 240 * u * sp;
          const dy = Math.sin(rad) * 190 * u * sp;
          return (
            <div key={v} style={{ position: "absolute", left: dx, top: dy, transform: `translate(-50%, -50%) scale(${sp})`,
              background: "#FFFFFF", border: `${4 * u}px solid #F97316`, borderRadius: 10 * u, padding: `${5 * u}px ${14 * u}px`,
              fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u, color: "#111827", whiteSpace: "nowrap" }}>{v}</div>
          );
        })}
      </div>
    </div>
  );
};

/** L117: Amber/cobalt RGB hue-strobe behind guardian angel + emerald hyssop ring + magenta pill stack + green NT/OT bar. */
export const HyssopHueStrobe: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const strobe = Math.floor(rel / 18) % 2 === 0;
  const kBar = kIn(f, t.frame + 42, 14);
  const chips = ["LEVITICUS 14:4", "LEVITICUS 14:52", "NUMBERS 19:2–6"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none",
      background: strobe ? "rgba(245, 158, 11, 0.16)" : "rgba(37, 99, 235, 0.24)" }}>
      <div style={{ position: "absolute", left: W * 0.44, top: H * 0.16, display: "flex", flexDirection: "column", gap: 10 * u }}>
        {chips.map((c, i) => (
          <div key={c} style={{ transform: `scale(${spring({ frame: rel - 12 - i * 10, fps, config: { damping: 14, stiffness: 145 } })})`,
            background: "linear-gradient(90deg, #9333EA, #EC4899)", borderRadius: 10 * u, padding: `${6 * u}px ${18 * u}px`,
            fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 20 * u, color: "#FFFFFF" }}>{c}</div>
        ))}
      </div>
      <div style={{ position: "absolute", left: W * 0.34, bottom: H * 0.15, opacity: kBar, background: "rgba(6, 78, 59, 0.94)",
        border: `${3 * u}px solid #10B981`, borderRadius: 16 * u, padding: `${16 * u}px ${22 * u}px` }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u, color: "#6EE7B7", marginBottom: 8 * u }}>
          PROPHETIC FULFILLMENTS · {t.text || "EXODUS 12:22"}
        </div>
        <div style={{ display: "flex", gap: 14 * u }}>
          <span style={{ background: "#16A34A", color: "#FFFFFF", padding: `${6 * u}px ${14 * u}px`, borderRadius: 8 * u, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u }}>NT: JOHN 19:28</span>
          <span style={{ background: "#15803D", color: "#FFFFFF", padding: `${6 * u}px ${14 * u}px`, borderRadius: 8 * u, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u }}>OT: PSALM 22:15</span>
        </div>
      </div>
    </div>
  );
};

/** L118: High-contrast monochrome flash backdrop + 6 converging crimson threat arrows aimed at center hero. */
export const SilhouetteThreatArrows: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const k = interpolate(rel, [18, 120], [0, 1], clamp);
  const whiteFlash = rel >= 90 && rel <= 155;
  const starts: [number, number][] = [[0.08, 0.22], [0.92, 0.22], [0.06, 0.54], [0.94, 0.54], [0.14, 0.84], [0.86, 0.84]];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none",
      background: whiteFlash ? "rgba(255,255,255,0.88)" : "rgba(0,0,0,0.45)" }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {starts.map(([sx, sy], i) => {
          const x0 = W * sx, y0 = H * sy;
          const x1 = x0 + (W * 0.50 - x0) * (0.28 + 0.34 * k);
          const y1 = y0 + (H * 0.58 - y0) * (0.28 + 0.34 * k);
          return <line key={i} x1={x0} y1={y0} x2={x1} y2={y1} stroke="#DC2626" strokeWidth={18 * u} strokeLinecap="round" />;
        })}
      </svg>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.14, transform: "translateX(-50%)",
        background: whiteFlash ? "#111827" : "#DC2626", borderRadius: 14 * u, padding: `${10 * u}px ${28 * u}px`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#FFFFFF" }}>
        {t.text || "HIGH CONTRAST FINALE"}
      </div>
    </div>
  );
};
