/** L119-L128 (S01-S10) Studio Original Ultra-Next-Level Signature Devices: 3D Codex, Astrolabe, Morphs, EKG, Dominoes, Blueprints. */
import React from "react";
import { spring } from "remotion";
import { interpolate } from "./safe";
import type { TextBlock } from "./types";
import { BODY_FONT, HAND_FONT, TITLE_FONT } from "./fonts";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease3 = (x: number) => 1 - Math.pow(1 - x, 3);
type P = { t: TextBlock; f: number; fps: number; W: number; H: number };
const kIn = (f: number, at: number, len = 12) => interpolate(f - at, [0, len], [0, 1], { ...clamp, easing: ease3 });

/** L119 (S01): 3D Parallax Sacred Codex Tunnel — 3 true perspective Z-planes with drifting Greek/Hebrew strips and gold focus card. */
export const ParallaxCodexTunnel: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const kZ = interpolate(rel, [0, 220], [0, 1], { ...clamp, easing: ease3 });
  const driftL = -rel * 1.4 * u;
  const driftR = rel * 1.2 * u;
  const leftEcho = t.items?.[0] || "בְּרֵאשִׁית · IN THE BEGINNING";
  const rightEcho = t.items?.[1] || "חֶסֶד · COVENANT MERCY";
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", perspective: 1200 * u,
      background: "radial-gradient(circle at 50% 48%, rgba(28,22,12,0.28), rgba(8,10,16,0.86) 80%)" }}>
      {/* Far atmospheric scripture echoes */}
      <div style={{ position: "absolute", left: W * 0.12 + driftL * 0.35, top: H * 0.18, opacity: 0.24, filter: `blur(${2.5 * u}px)`,
        transform: `translateZ(${(-160 + 50 * kZ) * u}px) rotateY(8deg)`,
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 48 * u, color: "#D4AF37", letterSpacing: 4 * u }}>
        {leftEcho}
      </div>
      {/* Mid translucent vellum ribbon pane */}
      <div style={{ position: "absolute", right: W * 0.08 + driftR * 0.4, bottom: H * 0.18, opacity: 0.34,
        transform: `translateZ(${(-70 + 30 * kZ) * u}px) rotateY(-10deg)`,
        background: "rgba(245, 222, 179, 0.12)", border: `${2 * u}px solid rgba(250, 204, 21, 0.35)`,
        borderRadius: 16 * u, padding: `${16 * u}px ${28 * u}px`,
        fontFamily: BODY_FONT, fontWeight: 800, fontSize: 32 * u, color: "#FDE68A" }}>
        {rightEcho}
      </div>
      {/* Focal front crystal verse pane advancing into camera */}
      <div style={{ position: "absolute", left: W * 0.56, top: H * 0.50, width: 780 * u,
        transform: `translate(-50%, -50%) translateZ(${(-40 + 65 * kZ) * u}px) scale(${0.92 + 0.08 * kZ})`,
        background: "linear-gradient(145deg, rgba(16, 20, 30, 0.94), rgba(24, 18, 10, 0.96))",
        border: `${4 * u}px solid #EAB308`, borderRadius: 22 * u, padding: `${36 * u}px ${44 * u}px`,
        boxShadow: `0 ${28 * u}px ${65 * u}px rgba(0,0,0,0.72), 0 0 ${36 * u}px rgba(234,179,8,0.28)` }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 20 * u, color: "#FACC15", letterSpacing: 3 * u, marginBottom: 12 * u }}>
          {t.ref || "SCRIPTURE CODEX"}
        </div>
        <div style={{ fontFamily: BODY_FONT, fontWeight: 800, fontSize: 34 * u, color: "#FFFDF7", lineHeight: 1.32 }}>
          {t.sub || t.text || "Open the ancient scroll."}
        </div>
      </div>
    </div>
  );
};

/** L120 (S02): Living Word-to-Symbol Calligraphy Morph — SIN stroke bends into thorn crown then straightens into luminous Cross. */
export const WordSymbolMorph: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const pWrite = interpolate(rel, [5, 70], [0, 1], clamp);
  const pThorn = interpolate(rel, [80, 150], [0, 1], { ...clamp, easing: ease3 });
  const pCross = interpolate(rel, [160, 230], [0, 1], { ...clamp, easing: ease3 });
  const phase = pCross > 0.25 ? "REDEEMED · CROSS" : pThorn > 0.25 ? "BONDAGE · THORN" : "CALLIGRAPHY · SIN";
  const ringSp = spring({ frame: rel - 175, fps, config: { damping: 12, stiffness: 120 } });
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none",
      background: "radial-gradient(circle at 50% 50%, rgba(30,22,18,0.45), rgba(8,10,14,0.88))" }}>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.16, transform: "translateX(-50%)",
        background: "#111827", border: `${3 * u}px solid ${pCross > 0.3 ? "#FACC15" : "#C96D3B"}`, borderRadius: 999,
        padding: `${8 * u}px ${28 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FFFFFF" }}>
        {phase}
      </div>
      <div style={{ position: "absolute", left: W * 0.5, top: H * 0.52, transform: "translate(-50%, -50%)",
        width: 720 * u, height: 460 * u, display: "flex", alignItems: "center", justifyContent: "center" }}>
        {pCross > 0.02 ? (
          <div style={{ position: "absolute", width: 420 * u, height: 420 * u, borderRadius: "50%",
            transform: `scale(${ringSp})`, opacity: pCross * 0.72,
            background: "radial-gradient(circle, rgba(250,204,21,0.55) 0%, rgba(201,109,59,0.22) 50%, rgba(0,0,0,0) 74%)" }} />
        ) : null}
        <svg width={700 * u} height={420 * u} viewBox="0 0 700 420">
          {/* Phase 1: Calligraphic S-I-N ribbon morphing cleanly */}
          <path d="M 130 250 C 175 110, 275 110, 320 210 C 365 310, 470 300, 560 175"
            fill="none" stroke="#F59E0B" strokeWidth={14 * u} strokeLinecap="round"
            strokeDasharray={900} strokeDashoffset={900 * (1 - pWrite)}
            opacity={1 - pThorn * 0.85} />
          {/* Phase 2: Tangled thorn knot ellipse */}
          <ellipse cx={350} cy={210} rx={165 * Math.max(0.01, pThorn)} ry={108 * Math.max(0.01, pThorn)}
            fill="none" stroke="#EF4444" strokeWidth={12 * u} strokeDasharray="24 14"
            opacity={pThorn * (1 - pCross)} />
          {/* Phase 3: Illuminated Cross beam */}
          <g opacity={pCross}>
            <line x1={350} y1={50} x2={350} y2={370} stroke="#FACC15" strokeWidth={24 * u} strokeLinecap="round" />
            <line x1={230} y1={145} x2={470} y2={145} stroke="#FACC15" strokeWidth={24 * u} strokeLinecap="round" />
          </g>
        </svg>
        <div style={{ position: "absolute", bottom: -16 * u, fontFamily: HAND_FONT, fontWeight: 700, fontSize: 40 * u,
          color: pCross > 0.3 ? "#FDE047" : "#F8FAFC", textShadow: "0 4px 14px rgba(0,0,0,0.85)" }}>
          {t.text || "From Curse Knot → Upright Cross"}
        </div>
      </div>
    </div>
  );
};

/** L121 (S03): Temporal Mirror Wipe — vertical brass astrolabe slider sweeping 2,000 years across identical seeker pose. */
export const TemporalMirrorWipe: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const pct = rel < 95 ? interpolate(rel, [15, 95], [16, 82], { ...clamp, easing: ease3 })
    : interpolate(rel, [95, 190], [82, 50], { ...clamp, easing: ease3 });
  const leftTitle = t.items?.[0] || "ANCIENT ERA";
  const rightTitle = t.items?.[1] || "MODERN ERA";
  const leftSub = t.defs?.[0] || t.sub || "Earlier baseline";
  const rightSub = t.defs?.[1] || t.text || "Present reality";
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {/* Left Era Tint */}
      <div style={{ position: "absolute", inset: 0, clipPath: `inset(0 ${100 - pct}% 0 0)`,
        background: "linear-gradient(135deg, rgba(180, 83, 9, 0.38), rgba(120, 53, 15, 0.25))",
        borderRight: "none" }}>
        <div style={{ position: "absolute", left: W * 0.07, top: H * 0.16, background: "#451A03",
          border: `${3 * u}px solid #F59E0B`, borderRadius: 12 * u, padding: `${10 * u}px ${22 * u}px`,
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 26 * u, color: "#FDE68A" }}>{leftTitle}</div>
        <div style={{ position: "absolute", left: W * 0.07, bottom: H * 0.16, background: "rgba(69,26,3,0.9)",
          borderRadius: 12 * u, padding: `${12 * u}px ${20 * u}px`, fontFamily: BODY_FONT, fontWeight: 700, fontSize: 22 * u, color: "#FEF3C7" }}>
          {leftSub}
        </div>
      </div>
      {/* Right Modern Teal Tint */}
      <div style={{ position: "absolute", inset: 0, clipPath: `inset(0 0 0 ${pct}%)`,
        background: "linear-gradient(135deg, rgba(13, 148, 136, 0.32), rgba(15, 23, 42, 0.42))" }}>
        <div style={{ position: "absolute", right: W * 0.07, top: H * 0.16, background: "#0F172A",
          border: `${3 * u}px solid #2DD4BF`, borderRadius: 12 * u, padding: `${10 * u}px ${22 * u}px`,
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 26 * u, color: "#99F6E4" }}>{rightTitle}</div>
        <div style={{ position: "absolute", right: W * 0.07, bottom: H * 0.16, background: "rgba(15,23,42,0.9)",
          borderRadius: 12 * u, padding: `${12 * u}px ${20 * u}px`, fontFamily: BODY_FONT, fontWeight: 700, fontSize: 22 * u, color: "#E0F2FE" }}>
          {rightSub}
        </div>
      </div>
      {/* Vertical Brass Astrolabe Divider Rail */}
      <div style={{ position: "absolute", left: `${pct}%`, top: H * 0.08, bottom: H * 0.08, width: 8 * u,
        transform: "translateX(-50%)", background: "linear-gradient(180deg, #FDE047, #C96D3B, #FDE047)",
        boxShadow: `0 0 ${26 * u}px rgba(250,204,21,0.75)` }}>
        <div style={{ position: "absolute", left: "50%", top: "50%", transform: "translate(-50%, -50%)",
          width: 64 * u, height: 64 * u, borderRadius: "50%", background: "#0F172A",
          border: `${5 * u}px solid #FACC15`, display: "flex", alignItems: "center", justifyContent: "center",
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FACC15" }}>⟺</div>
      </div>
    </div>
  );
};

/** L122 (S04): Scripture Pulse-Wave EKG Meter — rolling bottom pulse snapping crimson P-Q-R-S-T spike on shock beat. */
export const ScripturePulseEKG: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const spike = rel >= 115;
  const shockPop = spring({ frame: rel - 122, fps, config: { damping: 10, stiffness: 165 } });
  const pts: string[] = [];
  for (let i = 0; i <= 140; i++) {
    const xNorm = i / 140;
    const px = W * (0.06 + 0.88 * xNorm);
    let dy = Math.sin(xNorm * 28 - f * 0.25) * 14 * u;
    if (spike && xNorm > 0.44 && xNorm < 0.56) {
      const d = (xNorm - 0.50) * 60;
      dy = Math.abs(d) < 0.8 ? -125 * u : Math.abs(d) < 1.8 ? 65 * u : dy * 1.4;
    }
    pts.push(`${px.toFixed(1)},${(H * 0.78 + dy).toFixed(1)}`);
  }
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <polyline points={pts.join(" ")} fill="none" stroke={spike ? "#EF4444" : "#FACC15"} strokeWidth={6 * u}
          strokeLinejoin="round" strokeLinecap="round" style={{ filter: `drop-shadow(0 0 ${12 * u}px ${spike ? "#EF4444" : "#FACC15"})` }} />
      </svg>
      {spike ? (
        <div style={{ position: "absolute", left: W * 0.50, top: H * 0.44, transform: `translate(-50%, -50%) scale(${shockPop})`,
          background: "#7F1D1D", border: `${5 * u}px solid #FCA5A5`, borderRadius: 18 * u, padding: `${16 * u}px ${38 * u}px`,
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 48 * u, color: "#FFFFFF", boxShadow: "0 18px 40px rgba(0,0,0,0.65)" }}>
          {t.text || "BETRAYED FOR 30 SILVER"}
        </div>
      ) : null}
    </div>
  );
};

/** L123 (S05): Rotating Brass Celestial Astrolabe Dial — concentric engraved brass & sapphire rings locking BOOK·CH·VERSE. */
export const CelestialAstrolabeDial: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const kLock = interpolate(rel, [10, 95], [0, 1], { ...clamp, easing: ease3 });
  const rOut = 210 * (1 - kLock) + 18;
  const rIn = -260 * (1 - kLock) - 12;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.64, top: H * 0.50, transform: "translate(-50%, -50%)", width: 490 * u, height: 490 * u }}>
        <div style={{ position: "absolute", inset: 0, borderRadius: "50%", border: `${10 * u}px dashed #D4AF37`,
          transform: `rotate(${rOut}deg)`, boxShadow: `0 0 ${34 * u}px rgba(212,175,55,0.42)` }} />
        <div style={{ position: "absolute", inset: 46 * u, borderRadius: "50%", border: `${6 * u}px solid #38BDF8`,
          transform: `rotate(${rIn}deg)` }} />
        <div style={{ position: "absolute", inset: 108 * u, borderRadius: "50%", background: "rgba(9, 17, 36, 0.94)",
          border: `${6 * u}px solid #FACC15`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center",
          textAlign: "center", padding: 18 * u }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u, color: "#38BDF8", letterSpacing: 2 * u }}>{t.ref || "CHRONOLOGY LOCK"}</div>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, color: "#FFFFFF", marginTop: 4 * u }}>
            {t.text || "SCRIPTURE ANCHOR"}
          </div>
          <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 17 * u, color: "#FDE68A", marginTop: 4 * u }}>{t.sub || "Exact Text Alignment"}</div>
        </div>
      </div>
    </div>
  );
};

/** L124 (S06): Optical Brass Glass Magnifier — sliding brass lens refracting dimmed verse text into 1.38x glowing gold clarity. */
export const OpticalVerseMagnifier: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const lx = interpolate(rel, [25, 210], [W * 0.24, W * 0.74], { ...clamp, easing: ease3 });
  const ly = H * 0.50;
  const r = 175 * u;
  const passage = (t.sub || t.text || "SCRIPTURE IN FOCUS").toUpperCase();
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {/* Dimmed muted verse canvas */}
      <div style={{ position: "absolute", left: W * 0.14, right: W * 0.14, top: H * 0.50, transform: "translateY(-50%)",
        textAlign: "center", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 44 * u, color: "rgba(255,255,255,0.22)", lineHeight: 1.45 }}>
        {passage}
      </div>
      {/* Magnified golden illuminated clip inside moving circular lens */}
      <div style={{ position: "absolute", inset: 0, clipPath: `circle(${r}px at ${lx}px ${ly}px)`,
        background: "rgba(18, 16, 10, 0.78)" }}>
        <div style={{ position: "absolute", left: W * 0.14, right: W * 0.14, top: H * 0.50,
          transform: "translateY(-50%) scale(1.12)", transformOrigin: `${lx}px ${ly}px`,
          textAlign: "center", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 44 * u, color: "#FACC15",
          textShadow: "0 0 24px rgba(250,204,21,0.55)", lineHeight: 1.45 }}>
          {passage}
        </div>
      </div>
      {/* Brushed Brass Magnifying Lens Bezel */}
      <div style={{ position: "absolute", left: lx, top: ly, width: r * 2, height: r * 2,
        transform: "translate(-50%, -50%)", borderRadius: "50%", border: `${14 * u}px solid #D4AF37`,
        boxShadow: `0 ${18 * u}px ${44 * u}px rgba(0,0,0,0.6), inset 0 0 ${24 * u}px rgba(255,255,255,0.35)` }} />
    </div>
  );
};

/** L125 (S07): Isometric Prophecy Dominoes — 4 monolith blocks topple sequentially while 5th Messiah monolith stands glowing emerald. */
export const ProphecyDominoChain: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const cols = ["#7F1D1D", "#991B1B", "#B45309", "#C96D3B", "#059669"];
  const rawItems = (t.items && t.items.length >= 2) ? t.items.slice(0, 5) : ["PRIDE", "FALL", "DECAY", "LIMIT", "MERCY"];
  const slabs = rawItems.map((lbl, idx) => ({ lbl: String(lbl).toUpperCase(), col: cols[idx % cols.length] }));
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", perspective: 1000 * u }}>
      <div style={{ position: "absolute", left: W * 0.08, right: W * 0.08, bottom: H * 0.18,
        display: "flex", justifyContent: "space-between", alignItems: "flex-end" }}>
        {slabs.map((s, i) => {
          const isLast = i === 4;
          const hitAt = 40 + i * 26;
          const fallK = isLast ? 0 : interpolate(rel - hitAt, [0, 22], [0, 1], { ...clamp, easing: ease3 });
          const deg = fallK * 66;
          const sp = spring({ frame: rel - i * 8, fps, config: { damping: 14, stiffness: 135 } });
          return (
            <div key={s.lbl} style={{ width: 155 * u, height: 340 * u, transformOrigin: "bottom right",
              transform: `scale(${sp}) rotate(${deg}deg)`,
              background: `linear-gradient(160deg, ${s.col}, #0F172A)`,
              border: `${4 * u}px solid ${isLast ? "#6EE7B7" : "#FDE68A"}`, borderRadius: 14 * u,
              boxShadow: isLast ? `0 0 ${42 * u}px rgba(16,185,129,0.75)` : "0 16px 32px rgba(0,0,0,0.5)",
              display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", padding: 14 * u }}>
              <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u, color: "#CBD5E1" }}>0{i + 1}</div>
              <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 24 * u, color: "#FFFFFF", marginTop: 10 * u, textAlign: "center" }}>{s.lbl}</div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** L126 (S08): Voice-Synced Harmonic Aura Halo — concentric golden sound resonance rings blooming cleanly behind centered hero. */
export const VoiceHarmonicHalo: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  // Simulate voice cadence envelope bursts cleanly synced at syllable beats
  const env = 0.35 + 0.65 * Math.pow(Math.max(0, Math.sin(f * 0.34) * Math.cos(f * 0.13)), 2);
  const rings = [240, 350, 470, 600];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {rings.map((sz, i) => {
        const s = sz * u * (1 + env * (0.08 + i * 0.03));
        return (
          <div key={sz} style={{ position: "absolute", left: W * 0.50, top: H * 0.52, width: s, height: s,
            transform: "translate(-50%, -50%)", borderRadius: "50%",
            border: `${(4 - i * 0.6) * u}px solid rgba(250, 204, 21, ${(0.82 - i * 0.18) * env})`,
            boxShadow: `0 0 ${24 * u}px rgba(250, 204, 21, ${0.28 * env})` }} />
        );
      })}
      <div style={{ position: "absolute", left: W * 0.50, top: H * 0.15, transform: "translateX(-50%)",
        background: "rgba(15,23,42,0.92)", border: `${3 * u}px solid #FACC15`, borderRadius: 999,
        padding: `${8 * u}px ${26 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FACC15" }}>
        VOICE-ENVELOPE RESONANCE · {t.text || "SPEECH SYNCED"}
      </div>
    </div>
  );
};

/** L127 (S09): Extruded Isometric Blueprint Pop-Up — Temple walls draw via strokeDashoffset then fold upright in 3D tiers. */
export const BlueprintPopTemple: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const kDraw = interpolate(rel, [5, 85], [0, 1], clamp);
  const kFold = interpolate(rel, [90, 190], [0, 1], { ...clamp, easing: ease3 });
  const tierLabels = (t.items && t.items.length >= 3) ? t.items.slice(0, 3) : ["OUTER COURT", "HOLY PLACE", "HOLIEST OF ALL"];
  const tiers = [
    { lbl: String(tierLabels[0]).toUpperCase(), w: 660, h: 110, col: "rgba(201,109,59,0.28)" },
    { lbl: String(tierLabels[1]).toUpperCase(), w: 460, h: 100, col: "rgba(245,158,11,0.34)" },
    { lbl: String(tierLabels[2]).toUpperCase(), w: 280, h: 95, col: "rgba(250,204,21,0.44)" },
  ];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none", perspective: 1100 * u,
      background: "radial-gradient(circle at 50% 50%, rgba(15,28,58,0.65), rgba(6,10,22,0.92))" }}>
      <div style={{ position: "absolute", left: W * 0.50, top: H * 0.14, transform: "translateX(-50%)",
        fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#FDE68A", letterSpacing: 2 * u }}>
        {t.text || "TABERNACLE BLUEPRINT EXTRUSION"}
      </div>
      <div style={{ position: "absolute", left: W * 0.50, bottom: H * 0.16,
        transform: `translateX(-50%) rotateX(${55 * (1 - kFold) + 18 * kFold}deg)`,
        display: "flex", flexDirection: "column-reverse", alignItems: "center", gap: 14 * u }}>
        {tiers.map((tr, i) => (
          <div key={tr.lbl} style={{ width: tr.w * u * Math.max(0.05, kDraw), height: tr.h * u,
            background: tr.col, border: `${4 * u}px solid #FEF3C7`, borderRadius: 12 * u,
            transform: `translateY(${-kFold * i * 16 * u}px)`,
            display: "flex", alignItems: "center", justifyContent: "center",
            boxShadow: `0 ${14 * u}px ${32 * u}px rgba(0,0,0,0.45)`,
            fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FFFFFF" }}>
            {tr.lbl}
          </div>
        ))}
      </div>
    </div>
  );
};

/** L128 (S10): Ink-Wash Myth Dissolve & Forensic Polaroid Pull — laser-gold brush wipe strips charcoal myth blot to sunlit truth. */
export const InkWashMythDissolve: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const wipe = interpolate(rel, [65, 165], [0, 100], { ...clamp, easing: ease3 });
  const kPolaroid = spring({ frame: rel - 140, fps, config: { damping: 14, stiffness: 125 } });
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {/* Underneath: Clean Sunlit Truth Card */}
      <div style={{ position: "absolute", left: W * 0.08, top: H * 0.24, width: W * 0.52,
        background: "#FFFBEB", border: `${5 * u}px solid #D97706`, borderRadius: 20 * u, padding: 34 * u,
        boxShadow: "0 20px 44px rgba(0,0,0,0.45)" }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u, color: "#B45309", letterSpacing: 2 * u }}>BIBLICAL TRUTH UNCOVERED</div>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 38 * u, color: "#1E1B18", marginTop: 8 * u }}>
          {t.text || "Scripture Fulfilled Every Detail"}
        </div>
      </div>
      {/* Above: Dark Ink-Wash Myth Stamp wiped cleanly away left->right */}
      <div style={{ position: "absolute", left: W * 0.08, top: H * 0.24, width: W * 0.52, height: 225 * u,
        clipPath: `inset(0 0 0 ${wipe}%)`, background: "#111827", border: `${5 * u}px solid #DC2626`, borderRadius: 20 * u, padding: 34 * u,
        display: "flex", flexDirection: "column", justifyContent: "center" }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u, color: "#FCA5A5" }}>POPULAR MYTH</div>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 34 * u, color: "#E5E7EB", marginTop: 8 * u }}>
          {t.items?.[0] || "“Human life was cut out of pure anger.”"}
        </div>
      </div>
      {/* Forensic Polaroid Proof Card pulling out smoothly on right */}
      <div style={{ position: "absolute", right: W * 0.07, bottom: H * 0.16, width: 380 * u,
        transform: `rotate(-3deg) scale(${kPolaroid})`, opacity: kPolaroid,
        background: "#FFFFFF", borderRadius: 10 * u, padding: `${18 * u}px ${18 * u}px ${36 * u}px`,
        boxShadow: "0 24px 48px rgba(0,0,0,0.55)" }}>
        <div style={{ height: 210 * u, background: "linear-gradient(135deg, #1E293B, #0F766E)", borderRadius: 6 * u,
          display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center", padding: 18 * u,
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#FEF3C7" }}>
          {t.sub || t.ref || "GENESIS 3:22–24"}
        </div>
        <div style={{ marginTop: 14 * u, fontFamily: HAND_FONT, fontWeight: 700, fontSize: 26 * u, color: "#1E1B18", textAlign: "center" }}>
          {t.items?.[1] || "Verified in Scripture"}
        </div>
      </div>
    </div>
  );
};
