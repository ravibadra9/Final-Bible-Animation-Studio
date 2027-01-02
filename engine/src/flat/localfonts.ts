// Our fonts lie in the studio, so a render needs no internet. Must be the first import of index.tsx.
// @ts-ignore
import f0 from "./fonts/JTUSjIg1_i6t8kCHKm459Wlhyw.woff2";
// @ts-ignore
import f1 from "./fonts/1Ptgg87LROyAm3Kz-C8.woff2";
// @ts-ignore
import f2 from "./fonts/Fh4uPib9Iyv2ucM6pGQMWimMp004La2Cfw.woff2";
// @ts-ignore
import f3 from "./fonts/XLYgIZbkc4JPUL5CVArUVL0ntnAOSA.woff2";
const M: Record<string, string> = {
  "https://fonts.gstatic.com/s/montserrat/v31/JTUSjIg1_i6t8kCHKm459Wlhyw.woff2": f0,
  "https://fonts.gstatic.com/s/anton/v27/1Ptgg87LROyAm3Kz-C8.woff2": f1,
  "https://fonts.gstatic.com/s/permanentmarker/v16/Fh4uPib9Iyv2ucM6pGQMWimMp004La2Cfw.woff2": f2,
  "https://fonts.gstatic.com/s/specialelite/v20/XLYgIZbkc4JPUL5CVArUVL0ntnAOSA.woff2": f3,
};
if (typeof window !== "undefined" && window.FontFace) {
  const O = window.FontFace;
  window.FontFace = class extends O {
    constructor(n: string, s: string | BufferSource, d?: FontFaceDescriptors) {
      super(n, typeof s === "string" ? s.replace(/https:\/\/fonts\.gstatic\.com[^)'" ]+/g, (u) => M[u] ?? u) : s, d);
    }
  } as typeof FontFace;
}
export {};
