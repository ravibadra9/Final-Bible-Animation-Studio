// Checks the code of every cinema device on this PC and says which graphics card draws. usage (in engine): npx remotion render src/flat/cinecheck.tsx Check ../projects/cinema-kit/build/check --sequence --image-format=jpeg --gl=angle --log=verbose
import React, { useLayoutEffect } from "react";
import { Composition, registerRoot, useCurrentFrame } from "remotion";
import { CINE, LIB } from "./CineGL";
const K = Object.keys(CINE); let g: WebGL2RenderingContext;
const Check: React.FC = () => { const f = useCurrentFrame(); useLayoutEffect(() => {
  if (!g) { g = document.createElement("canvas").getContext("webgl2", { powerPreference: "high-performance" })!; const x = g.getExtension("WEBGL_debug_renderer_info"); console.log("CINE GPU " + (x ? g.getParameter(x.UNMASKED_RENDERER_WEBGL) : "?")); }
  const k = K[f], t = performance.now(), p = g.createProgram()!, sh = (ty: number, s: string) => { const q = g.createShader(ty)!; g.shaderSource(q, s); g.compileShader(q); g.attachShader(p, q); return q; };
  sh(g.VERTEX_SHADER, "#version 300 es\nin vec2 a;out vec2 uv;void main(){uv=a;gl_Position=vec4(a,0.,1.);}"); const s = sh(g.FRAGMENT_SHADER, `${LIB}\n${CINE[k][0]}\nvoid main(){o=vec4(dev(uv,(uv-.5)*vec2(1.7778,1.)),1.);}`); g.linkProgram(p); const ok = g.getProgramParameter(p, g.LINK_STATUS);
  console.log(`CINE ${ok ? "ok" : "BAD"} ${k} ${Math.round(performance.now() - t)}ms ${ok ? "" : (g.getShaderInfoLog(s) || g.getProgramInfoLog(p) || "").split("\n").slice(0, 3).join(" | ")}`); }, [f]); return null; };
registerRoot(() => <Composition id="Check" component={Check} width={64} height={64} fps={30} durationInFrames={K.length} />);