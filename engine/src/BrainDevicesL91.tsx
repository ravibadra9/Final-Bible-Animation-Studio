/** L91-L102 Editor's Brain custom visual devices extracted from 17 complete full-video #31-#50 @bible.animations studies (665.0 min). */
import React from "react";
import { spring } from "remotion";
import { interpolate } from "./safe";
import type { TextBlock } from "./types";
import { BODY_FONT, HAND_FONT, TITLE_FONT } from "./fonts";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease3 = (x: number) => 1 - Math.pow(1 - x, 3);
type P = { t: TextBlock; f: number; fps: number; W: number; H: number };
const kIn = (f: number, at: number, len = 10) => interpolate(f - at, [0, len], [0, 1], { ...clamp, easing: ease3 });
const itemAt = (t: TextBlock, i: number, step = 22) => t.itemFrames?.[i] ?? t.frame + 8 + i * step;

/** L91: Sunburst proportional stacked golden percentage stack + dotted SVG chapter leader lines. */
export const SunburstStack: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const cols = ["#FFE047", "#FFC229", "#F59E0B", "#D97706"];
  const heights = [275, 130, 88, 72];
  const its = t.items && t.items.length ? t.items : ["ANCIENT EMPIRES", "STONE TOWERS", "ROYAL DYNASTIES", "HUMAN CITIES"];
  const dfs = t.defs && t.defs.length ? t.defs : ["Rise and collapse", "Crumble into sand", "Last mere decades", "Outlived by one man"];
  const vals = t.values && t.values.length ? t.values : [58, 22, 12, 8];
  const rows = its.slice(0, 4).map((lb, i) => ({
    label: String(lb).toUpperCase(),
    pct: `${Math.round(vals[i] ?? Math.max(8, 50 - i * 14))}%`,
    h: heights[i] ?? 80,
    col: cols[i % cols.length],
    sub: String(dfs[i] || ""),
  }));
  const cardK = kIn(f, t.frame + 42, 14);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none",
      background: "radial-gradient(circle at 38% 54%, rgba(56,42,10,0.45), rgba(8,10,16,0.78))" }}>
      <div style={{ position: "absolute", left: W * 0.25, top: H * 0.14, width: 430 * u, display: "flex", flexDirection: "column", gap: 10 * u }}>
        {rows.map((r, i) => {
          const sp = spring({ frame: f - itemAt(t, i, 18), fps, config: { damping: 14, stiffness: 120 } });
          return (
            <div key={i} style={{ height: r.h * u * Math.max(0.01, sp), opacity: Math.min(1, sp * 1.4),
              background: r.col, borderRadius: 12 * u, border: `${4 * u}px solid #1E1404`, padding: `0 ${22 * u}px`,
              display: "flex", alignItems: "center", justifyContent: "space-between",
              boxShadow: `0 ${6 * u}px ${18 * u}px rgba(0,0,0,0.45)` }}>
              <span style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: (i === 3 ? 21 : 26) * u, color: "#1A1202", whiteSpace: "nowrap" }}>{r.label}</span>
              <span style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: (i === 3 ? 24 : 30) * u, color: "#1A1202" }}>{r.pct}</span>
            </div>
          );
        })}
      </div>
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {[0, 1, 2].map((i) => {
          const lk = kIn(f, t.frame + 28 + i * 16, 14);
          const y0 = H * (0.26 + i * 0.21);
          const y1 = H * (0.28 + i * 0.22);
          return (
            <path key={i} d={`M ${W * 0.475} ${y0} C ${W * 0.54} ${y0}, ${W * 0.56} ${y1}, ${W * 0.61} ${y1}`}
              fill="none" stroke="#FFE047" strokeWidth={4 * u} strokeDasharray={`${10 * u} ${10 * u}`}
              opacity={lk} />
          );
        })}
      </svg>
      <div style={{ position: "absolute", left: W * 0.61, top: H * 0.20, width: W * 0.31, opacity: cardK,
        transform: `translateY(${(1 - cardK) * 24 * u}px)`,
        background: "rgba(18, 22, 32, 0.94)", border: `${3 * u}px solid #FFE047`, borderRadius: 18 * u,
        padding: `${26 * u}px ${28 * u}px`, boxShadow: `0 ${14 * u}px ${32 * u}px rgba(0,0,0,0.55)` }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: "#FFE047", marginBottom: 14 * u }}>
          {t.text || "ONE LIFETIME COMPARISON"}
        </div>
        {rows.map((r, i) => (
          <div key={i} style={{ marginBottom: 14 * u, borderLeft: `${5 * u}px solid ${r.col}`, paddingLeft: 14 * u }}>
            <div style={{ fontFamily: TITLE_FONT, fontWeight: 800, fontSize: 22 * u, color: "#FFFFFF" }}>{r.label} ({r.pct})</div>
            <div style={{ fontFamily: BODY_FONT, fontWeight: 600, fontSize: 18 * u, color: "#CBD5E1" }}>{r.sub}</div>
          </div>
        ))}
      </div>
    </div>
  );
};

/** L92: Neon-green horizontal inventory highlight scan + overhead kinship relation pills. */
export const GreenInventoryScan: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const gear = t.items || ["BELT OF TRUTH", "BREASTPLATE", "SHIELD OF FAITH", "HELMET"];
  const kin = t.defs?.slice(0, 3) || ["CONTEXT", "MEANING", "TEXT"];
  const activeIdx = Math.min(gear.length - 1, Math.max(0, Math.floor((f - t.frame - 16) / 48)));
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.24, top: H * 0.14, display: "flex", gap: 18 * u }}>
        {kin.map((k, i) => {
          const sp = spring({ frame: f - t.frame - 10 - i * 12, fps, config: { damping: 14, stiffness: 150 } });
          return (
            <div key={i} style={{ transform: `scale(${sp})`, background: "#0F172A", border: `${3 * u}px solid #38BDF8`,
              borderRadius: 999, padding: `${8 * u}px ${22 * u}px`, fontFamily: TITLE_FONT, fontWeight: 800, fontSize: 22 * u, color: "#E0F2FE" }}>
              {k}
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", left: W * 0.30, right: W * 0.06, bottom: H * 0.12, display: "flex", gap: 22 * u }}>
        {gear.slice(0, 4).map((g, i) => {
          const on = i <= activeIdx && f > t.frame + 12;
          const cur = i === activeIdx && f > t.frame + 12;
          const sp = spring({ frame: f - itemAt(t, i, 12), fps, config: { damping: 13, stiffness: 135 } });
          return (
            <div key={i} style={{ flex: 1, height: 220 * u, transform: `scale(${sp * (cur ? 1.07 : 1)})`,
              background: on ? "rgba(8, 38, 22, 0.94)" : "rgba(24, 28, 36, 0.85)",
              border: `${cur ? 5 : 3}px solid ${on ? "#39FF6E" : "#4B5563"}`,
              borderRadius: 18 * u, padding: 18 * u, display: "flex", flexDirection: "column", justifyContent: "space-between",
              boxShadow: cur ? `0 0 ${34 * u}px rgba(57,255,110,0.65)` : "0 8px 18px rgba(0,0,0,0.4)",
              filter: on ? "none" : "saturate(0.15)" }}>
              <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u, color: on ? "#39FF6E" : "#9CA3AF" }}>
                SLOT 0{i + 1} · {on ? "ACTIVE" : "STANDBY"}
              </div>
              <div style={{ height: 64 * u, display: "flex", alignItems: "center", justifyContent: "center" }}>
                <div style={{ width: 64 * u, height: 64 * u, borderRadius: "50%", background: on ? "rgba(57,255,110,0.22)" : "rgba(156,163,175,0.16)",
                  border: `${3 * u}px solid ${on ? "#39FF6E" : "#6B7280"}`, display: "flex", alignItems: "center", justifyContent: "center",
                  fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 30 * u, color: on ? "#39FF6E" : "#9CA3AF" }}>
                  {i === 0 ? "B" : i === 1 ? "P" : i === 2 ? "S" : "H"}
                </div>
              </div>
              <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 21 * u, color: on ? "#FFFFFF" : "#9CA3AF", textAlign: "center" }}>{g}</div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** L93: 5-tier cyan-bordered stacked scripture waterfall + Hebrew/Greek root-morphology breakdown card. */
export const ProofWaterfallMorph: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const pills = t.items || [
    "JOB 40:15 · Behold Behemoth, which I made with you",
    "JOB 40:17 · His tail stiffens like a tall cedar",
    "JOB 40:19 · He is the first of the ways of God",
    "PSALM 74:14 · Crushed heads of the sea monster",
    "ISAIAH 27:1 · The fleeing, twisting serpent",
  ];
  const kMorph = kIn(f, t.frame + 18, 12);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.44, top: H * 0.11, width: W * 0.50, opacity: kMorph,
        transform: `translateY(${(1 - kMorph) * -18 * u}px)`,
        background: "rgba(9, 17, 29, 0.94)", border: `${3 * u}px solid #22D3EE`, borderRadius: 16 * u,
        padding: `${16 * u}px ${24 * u}px`, display: "flex", alignItems: "center", justifyContent: "space-between",
        boxShadow: `0 0 ${24 * u}px rgba(34,211,238,0.28)` }}>
        <div>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#38BDF8" }}>
            {t.original || "BEHEMOTH (בְּהֵמוֹת)"}
          </div>
          <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 21 * u, color: "#E2E8F0" }}>
            {t.translit || "Beh'hem (Great Beast) + -oth (Intensifies Magnitude)"}
          </div>
        </div>
        <div style={{ background: "#0891B2", color: "#FFFFFF", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 20 * u,
          padding: `${8 * u}px ${16 * u}px`, borderRadius: 10 * u }}>ROOT SPLIT</div>
      </div>
      <div style={{ position: "absolute", left: W * 0.44, top: H * 0.27, width: W * 0.50, display: "flex", flexDirection: "column", gap: 14 * u }}>
        {pills.slice(0, 5).map((p, i) => {
          const sp = spring({ frame: f - itemAt(t, i, 26), fps, config: { damping: 15, stiffness: 135 } });
          return (
            <div key={i} style={{ opacity: sp, transform: `translateX(${(1 - sp) * 60 * u}px)`,
              background: "rgba(10, 22, 34, 0.92)", border: `${3 * u}px solid #06B6D4`, borderRadius: 14 * u,
              padding: `${15 * u}px ${22 * u}px`, boxShadow: `0 ${6 * u}px ${18 * u}px rgba(0,0,0,0.42)`,
              fontFamily: BODY_FONT, fontWeight: 700, fontSize: 23 * u, color: "#F8FAFC" }}>
              <span style={{ color: "#22D3EE", fontWeight: 900, marginRight: 10 * u }}>#{i + 1}</span>
              {p}
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** L94: Escalating 3-tier threat scale hierarchy + translucent crimson/charcoal offset shadow echoes. */
export const ThreatScaleEcho: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const tiers = t.items || ["UNCLEAN SPIRIT", "PRINCIPALITIES", "RULERS & POWERS"];
  const scales = [0.46, 0.72, 1.0];
  const echoOff = 18 * Math.sin(f / 14) + 18;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.06, right: W * 0.06, bottom: H * 0.11, display: "flex", alignItems: "flex-end", justifyContent: "space-around" }}>
        {tiers.slice(0, 3).map((lbl, i) => {
          const sp = spring({ frame: f - itemAt(t, i, 32), fps, config: { damping: 12, stiffness: 110 } });
          const sc = scales[i];
          const bw = 200 * sc * u, bh = 380 * sc * u;
          return (
            <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 18 * u, transform: `scale(${sp})`, transformOrigin: "bottom center" }}>
              <div style={{ background: "#FFFFFF", color: "#111827", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u,
                padding: `${8 * u}px ${20 * u}px`, borderRadius: 999, transform: `rotate(${i % 2 === 0 ? -3 : 3}deg)`,
                boxShadow: "0 6px 14px rgba(0,0,0,0.4)" }}>{lbl}</div>
              <div style={{ position: "relative", width: bw, height: bh }}>
                <div style={{ position: "absolute", inset: 0, transform: `translate(${-echoOff * u}px, ${-4 * u}px)`, opacity: 0.42,
                  background: "#DC2626", borderRadius: `${bw * 0.48}px ${bw * 0.48}px ${18 * u}px ${18 * u}px` }} />
                <div style={{ position: "absolute", inset: 0, transform: `translate(${echoOff * u}px, ${4 * u}px)`, opacity: 0.34,
                  background: "#7F1D1D", borderRadius: `${bw * 0.48}px ${bw * 0.48}px ${18 * u}px ${18 * u}px` }} />
                <div style={{ position: "absolute", inset: 0, background: "linear-gradient(180deg, #991B1B, #1F0709)",
                  border: `${5 * u}px solid #FCA5A5`, borderRadius: `${bw * 0.48}px ${bw * 0.48}px ${18 * u}px ${18 * u}px`,
                  display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "flex-start", paddingTop: bh * 0.16 }}>
                  <div style={{ display: "flex", gap: bw * 0.18 }}>
                    <div style={{ width: bw * 0.16, height: bw * 0.1, background: "#FEF08A", borderRadius: 99 }} />
                    <div style={{ width: bw * 0.16, height: bw * 0.1, background: "#FEF08A", borderRadius: 99 }} />
                  </div>
                  <div style={{ marginTop: bh * 0.18, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 32 * sc * u, color: "#FEE2E2" }}>
                    TIER {i + 1}
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** L95: First-person widescreen dialer mockup + scrolling vertical year ruler + compact circular lineage tree. */
export const PhoneTickLineage: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const kPhone = kIn(f, t.frame + 8, 12);
  const years = (t.items && t.items.length ? t.items : ["ADAM 930", "SETH 912", "ENOSH 905", "JARED 962", "METHUS 969", "NOAH 950"]);
  const nodes = (t.defs && t.defs.length >= 4 ? t.defs : ["GENESIS 5", "ADAM", "ENOCH", "METHUS."]);
  const yrScroll = interpolate(f - t.frame, [20, 260], [0, 180 * u], clamp);
  const kTree = kIn(f, t.frame + 40, 14);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.06, top: H * 0.16, width: 320 * u, opacity: kTree,
        background: "rgba(255,255,255,0.95)", border: `${3 * u}px solid #1E293B`, borderRadius: 16 * u, padding: 18 * u,
        boxShadow: "0 10px 24px rgba(0,0,0,0.18)" }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 20 * u, color: "#0F172A", marginBottom: 12 * u, textAlign: "center" }}>{t.ref || "RECORD TREE"}</div>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 10 * u }}>
          <div style={{ padding: `0 ${14 * u}px`, minWidth: 96 * u, height: 56 * u, borderRadius: 999, background: "#FEF3C7", border: `${3 * u}px solid #D97706`,
            display: "flex", alignItems: "center", justifyContent: "center", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 15 * u, color: "#92400E" }}>{nodes[0]}</div>
          <div style={{ display: "flex", gap: 14 * u }}>
            {nodes.slice(1, 4).map((n, i) => (
              <div key={i} style={{ padding: `0 ${10 * u}px`, minWidth: 68 * u, height: 52 * u, borderRadius: 999, background: "#E0F2FE", border: `${3 * u}px solid #0284C7`,
                display: "flex", alignItems: "center", justifyContent: "center", fontFamily: TITLE_FONT, fontWeight: 800, fontSize: 12 * u, color: "#075985" }}>{n}</div>
            ))}
          </div>
        </div>
      </div>

      <div style={{ position: "absolute", left: W * 0.45, top: H * 0.56, transform: `translate(-50%, -50%) scale(${0.92 + 0.08 * kPhone})`, opacity: kPhone,
        width: 580 * u, height: 320 * u, borderRadius: 34 * u, background: "#0F172A", border: `${10 * u}px solid #1E293B`,
        padding: 20 * u, boxShadow: "0 20px 44px rgba(0,0,0,0.38)", display: "flex", flexDirection: "column", justifyContent: "space-between" }}>
        <div style={{ display: "flex", justifyContent: "space-between", fontFamily: BODY_FONT, fontWeight: 700, fontSize: 16 * u, color: "#94A3B8" }}>
          <span>DATA LOG</span><span>{t.ref || "CHRONOLOGY"}</span>
        </div>
        <div style={{ background: "#1E293B", borderRadius: 16 * u, padding: `${16 * u}px ${20 * u}px`, textAlign: "center" }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 32 * u, color: "#38BDF8", letterSpacing: 1 * u }}>{t.text || "CHRONOLOGY CHECK"}</div>
          <div style={{ fontFamily: BODY_FONT, fontWeight: 600, fontSize: 18 * u, color: "#CBD5E1", marginTop: 4 * u }}>{t.sub || "Direct Scripture Verification"}</div>
        </div>
        <div style={{ display: "flex", justifyContent: "center", gap: 18 * u }}>
          {["1", "2", "3", "PLOT"].map((b, i) => (
            <div key={i} style={{ width: i === 3 ? 110 * u : 58 * u, height: 48 * u, borderRadius: 999,
              background: i === 3 ? "#22C55E" : "#334155", display: "flex", alignItems: "center", justifyContent: "center",
              fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 20 * u, color: "#FFFFFF" }}>{b}</div>
          ))}
        </div>
      </div>

      <div style={{ position: "absolute", right: W * 0.05, top: H * 0.15, bottom: H * 0.14, width: 210 * u,
        background: "rgba(15,23,42,0.92)", borderRadius: 16 * u, border: `${3 * u}px solid #475569`, padding: 14 * u,
        display: "flex", flexDirection: "column" }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u, color: "#FBBF24", textAlign: "center", marginBottom: 12 * u }}>TIMELINE</div>
        <div style={{ flex: 1, overflow: "hidden", paddingTop: 6 * u }}>
          <div style={{ transform: `translateY(${-yrScroll}px)`, display: "flex", flexDirection: "column", gap: 36 * u }}>
            {years.map((y, i) => (
              <div key={i} style={{ display: "flex", alignItems: "center", gap: 10 * u }}>
                <div style={{ width: 16 * u, height: 4 * u, background: i === 4 ? "#22D3EE" : "#94A3B8" }} />
                <span style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: i === 4 ? "#22D3EE" : "#F8FAFC", whiteSpace: "nowrap" }}>{y}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

/** L96: Concentric counter-rotating gyroscope Ophanim eye rings + 4-way OMNISCIENCE cross axes over monochrome backdrop. */
export const OphanimMonoCoat: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const k = kIn(f, t.frame + 10, 14);
  const rot1 = f * 0.65, rot2 = -f * 0.95;
  const axes = ["PAST", "PRESENT", "FUTURE", "SECRETS"];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.10, top: H * 0.14, opacity: k, background: "#0F172A", border: `${3 * u}px solid #FBBF24`,
        borderRadius: 12 * u, padding: `${10 * u}px ${18 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FDE68A" }}>
        COLOR RELIC ISOLATED IN MONOCHROME FLASHBACK
      </div>
      <div style={{ position: "absolute", left: W * 0.72, top: H * 0.50, transform: "translate(-50%, -50%)", width: 420 * u, height: 420 * u, opacity: k }}>
        <div style={{ position: "absolute", inset: 0, borderRadius: "50%", border: `${8 * u}px dashed #FACC15`,
          transform: `rotate(${rot1}deg)`, boxShadow: `0 0 ${28 * u}px rgba(250,204,21,0.45)` }} />
        <div style={{ position: "absolute", inset: 54 * u, borderRadius: "50%", border: `${6 * u}px solid #38BDF8`,
          transform: `rotate(${rot2}deg)` }} />
        <div style={{ position: "absolute", inset: 112 * u, borderRadius: "50%", background: "#09111E", border: `${5 * u}px solid #FFFFFF`,
          display: "flex", alignItems: "center", justifyContent: "center", textAlign: "center",
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 24 * u, color: "#FACC15" }}>
          {t.text || "OMNISCIENCE"}
        </div>
        {axes.map((ax, i) => {
          const ang = i * 90;
          const pos = [
            { left: "50%", top: -28 * u, tr: "translateX(-50%)" },
            { right: -64 * u, top: "50%", tr: "translateY(-50%)" },
            { left: "50%", bottom: -28 * u, tr: "translateX(-50%)" },
            { left: -64 * u, top: "50%", tr: "translateY(-50%)" },
          ][i];
          return (
            <div key={ax} style={{ position: "absolute", ...pos, transform: pos.tr, background: "#0F172A", border: `${2 * u}px solid #38BDF8`,
              padding: `${4 * u}px ${12 * u}px`, borderRadius: 8 * u, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u, color: "#FFFFFF" }}
              data-ang={ang}>
              {ax}
            </div>
          );
        })}
      </div>
    </div>
  );
};

/** L97: White-framed real documentary clip inset with italic source citation + symmetrical 3-judge courtroom bench. */
export const DocClipCourtBench: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const kClip = kIn(f, t.frame + 8, 12);
  const kBench = kIn(f, t.frame + 24, 14);
  const cards = t.items || ["EXHIBIT A · GENESIS TEXT", "EXHIBIT B · HISTORICAL ARCHIVE", "VERDICT · PROVEN"];
  const cardIdx = Math.min(cards.length - 1, Math.max(0, Math.floor((f - t.frame - 28) / 70)));
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.06, top: H * 0.15, width: 470 * u, opacity: kClip,
        transform: `scale(${0.96 + 0.04 * kClip})`, background: "#0B1120", border: `${7 * u}px solid #FFFFFF`,
        borderRadius: 8 * u, padding: 20 * u, boxShadow: "0 18px 36px rgba(0,0,0,0.45)" }}>
        <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 14 * u }}>
          <span style={{ background: "#EF4444", color: "#FFFFFF", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u, padding: `${3 * u}px ${10 * u}px`, borderRadius: 6 * u }}>INTERVIEW CLIP</span>
          <span style={{ color: "#94A3B8", fontFamily: BODY_FONT, fontSize: 16 * u }}>00:14:22</span>
        </div>
        <div style={{ height: 180 * u, background: "linear-gradient(135deg, #1E293B, #0F172A)", borderRadius: 6 * u,
          display: "flex", alignItems: "center", justifyContent: "center", gap: 22 * u }}>
          <div style={{ width: 92 * u, height: 92 * u, borderRadius: "50%", background: "#CBD5E1", border: `${4 * u}px solid #FFFFFF` }} />
          <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 22 * u, color: "#E2E8F0", width: 250 * u }}>
            {t.sub || "“Every primary historical witness confirmed the record.”"}
          </div>
        </div>
        <div style={{ marginTop: 12 * u, fontFamily: BODY_FONT, fontStyle: "italic", fontWeight: 700, fontSize: 17 * u, color: "#CBD5E1" }}>
          {t.ref || "Source: Biblical Manuscript & Chronology Record"}
        </div>
      </div>

      <div style={{ position: "absolute", right: W * 0.05, bottom: H * 0.12, width: 690 * u, opacity: kBench,
        transform: `translateY(${(1 - kBench) * 30 * u}px)` }}>
        <div style={{ display: "flex", justifyContent: "space-around", marginBottom: -10 * u }}>
          {(t.defs?.slice(0, 3) || ["TEXT", "HISTORY", "CONTEXT"]).map((j, i) => (
            <div key={i} style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
              <div style={{ width: 68 * u, height: 68 * u, borderRadius: "50%", background: "#FFFFFF", border: `${4 * u}px solid #1E1B18` }} />
              <div style={{ width: 108 * u, height: 74 * u, background: "#334155", borderRadius: `${26 * u}px ${26 * u}px 0 0`,
                border: `${4 * u}px solid #1E1B18`, display: "flex", alignItems: "center", justifyContent: "center",
                fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u, color: "#FDE68A" }}>{j}</div>
            </div>
          ))}
        </div>
        <div style={{ background: "#78350F", border: `${5 * u}px solid #291506`, borderRadius: 14 * u, padding: `${18 * u}px ${22 * u}px`,
          display: "flex", alignItems: "center", justifyContent: "space-between", boxShadow: "0 16px 32px rgba(0,0,0,0.45)" }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 26 * u, color: "#FEF3C7" }}>{t.text || "WITNESS BENCH"}</div>
          <div key={cardIdx} style={{ background: "#FFFFFF", border: `${4 * u}px solid #0F172A`, borderRadius: 10 * u,
            padding: `${10 * u}px ${22 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#0F172A",
            transform: `scale(${spring({ frame: f - t.frame - 28 - cardIdx * 70, fps, config: { damping: 14, stiffness: 150 } })})` }}>
            {cards[cardIdx]}
          </div>
        </div>
      </div>
    </div>
  );
};

/** L98: Rapid sub-second sun/moon flicker preamble -> 3-column matte-black temptation icon architecture. */
export const DarkIconTemptGrid: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const cols = t.items || ["COLUMN A", "COLUMN B", "COLUMN C"];
  const subs = t.defs || ["EVIDENCE 1", "EVIDENCE 2", "EVIDENCE 3"];
  const icons = ["I", "II", "III"];
  const rel = f - t.frame;
  const gridMode = rel >= 68;
  const isMoon = Math.floor(rel / 10) % 2 === 1;
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      {!gridMode ? (
        <div style={{ position: "absolute", inset: 0, background: isMoon ? "rgba(15, 23, 62, 0.58)" : "rgba(255, 165, 36, 0.28)" }}>
          <div style={{ position: "absolute", right: W * 0.14, top: H * 0.18, width: 120 * u, height: 120 * u, borderRadius: "50%",
            background: isMoon ? "#E2E8F0" : "#FDE047", boxShadow: `0 0 ${46 * u}px ${isMoon ? "#93C5FD" : "#F59E0B"}` }} />
          <div style={{ position: "absolute", left: W * 0.5, top: H * 0.22, transform: "translateX(-50%)", background: "#0F172A",
            border: `${3 * u}px solid ${isMoon ? "#93C5FD" : "#FACC15"}`, borderRadius: 14 * u, padding: `${10 * u}px ${26 * u}px`,
            fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 32 * u, color: "#FFFFFF" }}>
            {isMoon ? "NIGHT 39 · FASTING IN DESERT" : "DAY 40 · WILDERNESS TRIAL"}
          </div>
        </div>
      ) : (
        <div style={{ position: "absolute", inset: 0, background: "rgba(5, 6, 9, 0.92)", display: "flex", padding: `${110 * u}px ${70 * u}px ${85 * u}px`, gap: 22 * u }}>
          {cols.slice(0, 3).map((c, i) => {
            const sp = spring({ frame: f - t.frame - 68 - i * 24, fps, config: { damping: 14, stiffness: 140 } });
            return (
              <div key={i} style={{ flex: 1, transform: `scale(${sp})`, background: "#0B0D12", border: `${3 * u}px solid #262B36`,
                borderRadius: 16 * u, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 24 * u, padding: 26 * u }}>
                <div style={{ width: 120 * u, height: 120 * u, borderRadius: "50%", background: "rgba(239, 68, 68, 0.16)",
                  border: `${4 * u}px solid #EF4444`, display: "flex", alignItems: "center", justifyContent: "center",
                  fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 26 * u, color: "#FCA5A5" }}>{icons[i]}</div>
                <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 32 * u, color: "#FFFFFF", textAlign: "center" }}>{c}</div>
                <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 21 * u, color: "#9CA3AF", textAlign: "center" }}>{subs[i]}</div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};

/** L99: Orange comic explosion aura burst behind unmoved hero + snowy peak zigzag switchback flag milestones. */
export const ComicAuraSwitchback: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const blast = spring({ frame: rel - 16, fps, config: { damping: 9, stiffness: 130 } });
  const pulse = 1 + 0.08 * Math.sin(f / 5);
  const flags = [
    { x: 0.62, y: 0.72, lbl: "COURAGE", at: 26 },
    { x: 0.78, y: 0.56, lbl: "ENDURANCE", at: 68 },
    { x: 0.68, y: 0.39, lbl: "SACRIFICE", at: 112 },
    { x: 0.77, y: 0.22, lbl: "HUMILITY", at: 158 },
  ];
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.26, top: H * 0.58, transform: `translate(-50%, -50%) scale(${blast * pulse})`,
        width: 480 * u, height: 480 * u, opacity: blast * 0.85,
        background: "radial-gradient(circle, rgba(255,215,64,0.85) 0%, rgba(249,115,22,0.55) 45%, rgba(0,0,0,0) 74%)",
        clipPath: "polygon(50% 0%,63% 24%,92% 14%,76% 40%,100% 56%,73% 68%,88% 95%,57% 79%,45% 100%,35% 76%,8% 90%,24% 62%,0% 45%,28% 36%,14% 10%,41% 24%)" }} />
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <polygon points={`${W * 0.52},${H * 0.88} ${W * 0.76},${H * 0.18} ${W * 0.96},${H * 0.88}`}
          fill="rgba(30,41,59,0.82)" stroke="#E2E8F0" strokeWidth={5 * u} />
        <polyline points={`${W * 0.59},${H * 0.78} ${W * 0.81},${H * 0.62} ${W * 0.66},${H * 0.46} ${W * 0.77},${H * 0.24}`}
          fill="none" stroke="#FDE047" strokeWidth={6 * u} strokeDasharray={`${14 * u} ${10 * u}`} />
      </svg>
      {flags.map((fl, i) => {
        const sp = spring({ frame: rel - fl.at, fps, config: { damping: 12, stiffness: 150 } });
        const lit = rel >= fl.at + 10;
        return (
          <div key={i} style={{ position: "absolute", left: W * fl.x, top: H * fl.y, transform: `translate(-50%, -50%) scale(${sp})`,
            background: lit ? "#16A34A" : "#DC2626", border: `${3 * u}px solid #FFFFFF`, borderRadius: 10 * u,
            padding: `${6 * u}px ${16 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 19 * u, color: "#FFFFFF",
            boxShadow: "0 6px 16px rgba(0,0,0,0.45)" }}>
            {fl.lbl}
          </div>
        );
      })}
    </div>
  );
};

/** L100: Persistent top-left virtue stamp + dual-color keyword contrast cards + chiastic diamond kite + outro preview corner. */
export const VirtueBadgeKwOutro: React.FC<P> = ({ t, f, W, H }) => {
  const u = H / 1080;
  const virtues = t.items || ["HUMILITY", "STRENGTH", "TOUGHNESS", "SELF SACRIFICE"];
  const vIdx = Math.min(virtues.length - 1, Math.max(0, Math.floor((f - t.frame) / 62)));
  const kCard = kIn(f, t.frame + 18, 12);
  const kKite = kIn(f, t.frame + 48, 16);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.04, top: H * 0.14, background: "rgba(15,23,42,0.88)",
        border: `${3 * u}px solid #38BDF8`, borderRadius: 14 * u, padding: `${10 * u}px ${22 * u}px` }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 14 * u, color: "#38BDF8", letterSpacing: 1.5 * u }}>PINNED VIRTUE TRACKER</div>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 32 * u, color: "#FFFFFF" }}>{virtues[vIdx]}</div>
      </div>

      <div style={{ position: "absolute", left: W * 0.06, top: H * 0.34, width: W * 0.49, opacity: kCard,
        display: "flex", flexDirection: "column", gap: 18 * u }}>
        <div style={{ background: "rgba(17,24,39,0.94)", borderLeft: `${8 * u}px solid #FF5B5B`, borderRadius: 14 * u, padding: 22 * u }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#94A3B8" }}>{t.items?.[0] || "CLAUSE A"}</div>
          <div style={{ fontFamily: BODY_FONT, fontWeight: 800, fontSize: 28 * u, color: "#FFFFFF", marginTop: 6 * u }}>
            {t.defs?.[0] || t.text || "Opening turn"}
          </div>
        </div>
        <div style={{ background: "rgba(17,24,39,0.94)", borderLeft: `${8 * u}px solid #2EE5C4`, borderRadius: 14 * u, padding: 22 * u }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#94A3B8" }}>{t.items?.[1] || "CLAUSE B"}</div>
          <div style={{ fontFamily: BODY_FONT, fontWeight: 800, fontSize: 28 * u, color: "#FFFFFF", marginTop: 6 * u }}>
            {t.defs?.[1] || t.sub || "Mirrored resolution"}
          </div>
        </div>
      </div>

      <div style={{ position: "absolute", right: W * 0.07, top: H * 0.24, width: 320 * u, height: 220 * u, opacity: kKite,
        background: "rgba(15,23,42,0.88)", border: `${3 * u}px solid #A78BFA`, borderRadius: 16 * u, padding: 16 * u }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 18 * u, color: "#C4B5FD", textAlign: "center" }}>CHIASTIC KITE</div>
        <svg width={280 * u} height={150 * u}>
          <polygon points={`${140 * u},${14 * u} ${260 * u},${74 * u} ${140 * u},${134 * u} ${20 * u},${74 * u}`}
            fill="rgba(167,139,250,0.22)" stroke="#A78BFA" strokeWidth={4 * u} />
        </svg>
      </div>

      <div style={{ position: "absolute", right: W * 0.07, bottom: H * 0.14, width: 320 * u, opacity: kKite,
        background: "#111827", border: `${3 * u}px solid #FACC15`, borderRadius: 14 * u, padding: 14 * u,
        display: "flex", alignItems: "center", justifyContent: "space-between" }}>
        <div>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 15 * u, color: "#FACC15" }}>MOST VIEWED NEXT</div>
          <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 18 * u, color: "#FFFFFF" }}>3-Month Deep Study</div>
        </div>
        <div style={{ width: 46 * u, height: 46 * u, borderRadius: "50%", background: "#EF4444", color: "#FFFFFF",
          display: "flex", alignItems: "center", justifyContent: "center", fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u }}>▶</div>
      </div>
    </div>
  );
};

/** L101: 3 stacked crimson/teal/purple timeline ribbons + triangular prophecy split + dual math card. */
export const TricolorPropheticRibbons: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const bands = [
    { lbl: t.items?.[0] || "PHASE 1 · WARNING", col: "#DC2626" },
    { lbl: t.items?.[1] || "PHASE 2 · GUARDED GATE", col: "#0D9488" },
    { lbl: t.items?.[2] || "PHASE 3 · RESTORATION", col: "#7C3AED" },
  ];
  const tri = t.defs?.slice(0, 3) || ["BEFORE FALL", "FALLEN AGE", "NEW CREATION"];
  const kTri = kIn(f, t.frame + 42, 14);
  const kMath = kIn(f, t.frame + 64, 14);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.08, right: W * 0.08, top: H * 0.13, display: "flex", flexDirection: "column", gap: 14 * u }}>
        {bands.map((b, i) => {
          const k = kIn(f, itemAt(t, i, 14), 14);
          return (
            <div key={i} style={{ width: `${k * 100}%`, overflow: "hidden", height: 58 * u, background: b.col,
              border: `${4 * u}px solid #1E1B18`, borderRadius: 12 * u, display: "flex", alignItems: "center", padding: `0 ${24 * u}px`,
              boxShadow: "0 8px 18px rgba(0,0,0,0.45)" }}>
              <span style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#FFFFFF", whiteSpace: "nowrap" }}>{b.lbl}</span>
            </div>
          );
        })}
      </div>

      <div style={{ position: "absolute", left: W * 0.08, bottom: H * 0.13, width: W * 0.40, height: H * 0.34, opacity: kTri,
        background: "rgba(15,23,42,0.92)", border: `${3 * u}px solid #38BDF8`, borderRadius: 16 * u, padding: 20 * u,
        display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "space-between" }}>
        <div style={{ background: "#0284C7", padding: `${8 * u}px ${22 * u}px`, borderRadius: 10 * u, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 24 * u, color: "#FFFFFF" }}>{t.text || "TIMELINE ARC"}</div>
        <div style={{ display: "flex", width: "100%", justifyContent: "space-between" }}>
          {tri.slice(0, 2).map((w) => (
            <div key={w} style={{ background: "#1E293B", border: `${2 * u}px solid #38BDF8`, padding: `${8 * u}px ${16 * u}px`,
              borderRadius: 10 * u, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 20 * u, color: "#E0F2FE" }}>{w}</div>
          ))}
        </div>
        <div style={{ background: "#F59E0B", padding: `${8 * u}px ${22 * u}px`, borderRadius: 10 * u, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 22 * u, color: "#1E1404" }}>{tri[2]}</div>
      </div>

      <div style={{ position: "absolute", right: W * 0.08, bottom: H * 0.13, width: W * 0.40, height: H * 0.34, opacity: kMath,
        transform: `scale(${spring({ frame: f - t.frame - 64, fps, config: { damping: 14, stiffness: 135 } })})`,
        background: "rgba(15,23,42,0.94)", border: `${3 * u}px solid #FACC15`, borderRadius: 16 * u, padding: 24 * u,
        display: "flex", flexDirection: "column", justifyContent: "center", gap: 16 * u }}>
        <div style={{ display: "flex", gap: 14 * u, justifyContent: "center" }}>
          <div style={{ background: "#1E293B", border: `${2 * u}px solid #FACC15`, borderRadius: 12 * u, padding: 14 * u, textAlign: "center", flex: 1 }}>
            <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 26 * u, color: "#FACC15" }}>{t.ref || "SCRIPTURE"}</div>
            <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 17 * u, color: "#CBD5E1" }}>Text anchor</div>
          </div>
          <div style={{ background: "#1E293B", border: `${2 * u}px solid #FACC15`, borderRadius: 12 * u, padding: 14 * u, textAlign: "center", flex: 1 }}>
            <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 26 * u, color: "#FACC15" }}>{t.sub || "CONTEXT"}</div>
            <div style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 17 * u, color: "#CBD5E1" }}>Meaning verified</div>
          </div>
        </div>
        <div style={{ background: "#FACC15", borderRadius: 12 * u, padding: 12 * u, textAlign: "center",
          fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 28 * u, color: "#141414" }}>{t.text || "VERIFIED IN CONTEXT"}</div>
      </div>
    </div>
  );
};

/** L102: Pinned numbered debate banner across rapid world switching + tilted white self-reference thumbnail inset. */
export const SelfRefDebateHeader: React.FC<P> = ({ t, f, fps, W, H }) => {
  const u = H / 1080;
  const rel = Math.max(0, f - t.frame);
  const heavenCut = rel >= 145;
  const kRef = kIn(f, t.frame + 16, 12);
  const kSermon = kIn(f, t.frame + 54, 12);
  return (
    <div style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
      <div style={{ position: "absolute", left: W * 0.06, right: W * 0.22, top: H * 0.095,
        background: "rgba(15, 23, 42, 0.94)", border: `${3 * u}px solid #FACC15`, borderRadius: 14 * u,
        padding: `${12 * u}px ${24 * u}px`, display: "flex", alignItems: "center", justifyContent: "space-between",
        boxShadow: "0 10px 24px rgba(0,0,0,0.45)" }}>
        <span style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 26 * u, color: "#FDE047" }}>
          {t.text || "#3 · DO PEOPLE STOP SINNING IN HELL?"}
        </span>
        <span style={{ background: heavenCut ? "#0EA5E9" : "#DC2626", color: "#FFFFFF", borderRadius: 8 * u,
          padding: `${5 * u}px ${14 * u}px`, fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 17 * u }}>
          {heavenCut ? "COURTROOM VERDICT" : "REVELATION DEBATE"}
        </span>
      </div>

      <div style={{ position: "absolute", left: W * 0.06, top: H * 0.24, width: 470 * u, opacity: kRef,
        transform: `rotate(-3deg) scale(${0.92 + 0.08 * kRef})`, background: "#0F172A", border: `${6 * u}px solid #FFFFFF`,
        borderRadius: 14 * u, padding: 18 * u, boxShadow: "0 20px 40px rgba(0,0,0,0.55)" }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u, color: "#FACC15", marginBottom: 8 * u }}>EARLIER CHANNEL EPISODE</div>
        <div style={{ height: 210 * u, borderRadius: 10 * u, background: "linear-gradient(135deg, #7F1D1D, #1E1B4B)",
          border: `${3 * u}px solid #FCA5A5`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", padding: 18 * u }}>
          <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 32 * u, color: "#FFFFFF", textAlign: "center", lineHeight: 1.15 }}>
            WHAT JESUS ACTUALLY SAID
          </div>
          <div style={{ marginTop: 12 * u, background: "#FACC15", color: "#111827", borderRadius: 999, padding: `${5 * u}px ${16 * u}px`,
            fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 16 * u }}>RECALL LINK</div>
        </div>
      </div>

      <div style={{ position: "absolute", right: W * 0.06, bottom: H * 0.14, width: 520 * u, opacity: kSermon,
        transform: `scale(${spring({ frame: rel - 54, fps, config: { damping: 14, stiffness: 135 } })})`,
        background: "#0B1120", border: `${4 * u}px solid #475569`, borderRadius: 16 * u, padding: 20 * u }}>
        <div style={{ fontFamily: TITLE_FONT, fontWeight: 900, fontSize: 19 * u, color: "#38BDF8", marginBottom: 10 * u }}>
          QUESTIONS ABOUT ECT VIEW
        </div>
        {["1. Is experience identical for everyone?", "2. Do sinners still want God?", "3. Do people keep sinning?"].map((q, i) => (
          <div key={i} style={{ fontFamily: BODY_FONT, fontWeight: 700, fontSize: 21 * u,
            color: i === 2 && heavenCut ? "#FDE047" : "#E2E8F0", padding: `${6 * u}px 0`,
            borderBottom: i < 2 ? "1px solid rgba(148,163,184,0.22)" : "none" }}>{q}</div>
        ))}
      </div>
    </div>
  );
};
