import { loadFont as loadMontserrat } from "@remotion/google-fonts/Montserrat";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadBaloo } from "@remotion/google-fonts/Baloo2";
import { loadFont as loadLilita } from "@remotion/google-fonts/LilitaOne";
import { loadFont as loadNunito } from "@remotion/google-fonts/Nunito";
import { loadFont as loadCaveat } from "@remotion/google-fonts/Caveat";
import { loadFont as loadPlayfair } from "@remotion/google-fonts/PlayfairDisplay";

// owner 2026-12-14: "some fonts are so simple" -> chunky rounded display font for titles, rounder heavy body font
// owner 2026-12-14 (2nd): "still basic fonts" -> Lilita One, a heavy rounded display face, for every title style
export const TITLE_FONT = loadLilita("normal", { weights: ["400"], subsets: ["latin"] }).fontFamily;
export const ROUND_FONT = loadBaloo("normal", { weights: ["600", "700", "800"], subsets: ["latin"] }).fontFamily;
export const BODY_FONT = loadNunito("normal", { weights: ["700", "800", "900"], subsets: ["latin"] }).fontFamily;
export const PLAIN_FONT = loadInter("normal", { weights: ["500", "600", "700"], subsets: ["latin"] }).fontFamily;
export const SERIF_FONT = loadPlayfair("normal", { weights: ["700", "900"], subsets: ["latin"] }).fontFamily;
export const HAND_FONT = loadCaveat("normal", { weights: ["600", "700"], subsets: ["latin"] }).fontFamily;
export const THIN_FONT = loadBaloo("normal", { weights: ["700", "800"], subsets: ["latin"] }).fontFamily; // was Montserrat 300 (too thin, owner 2026-12-14) // Ref 10 quiet text (J18/J20)
