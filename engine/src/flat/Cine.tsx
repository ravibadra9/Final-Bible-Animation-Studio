// THE CINEMA KIT (owner, 2026-12-24): 100 devices with REAL motion (rain, storm, fire, water, light). Drawn on the graphics card, with light that falls on our people.
// d: k (name), bg, figs (like Scene), b: {bg, figs} = second scene, t = big word, fs/tx/ty = its size and place (pixels), go = when the event happens, lx/ly = light (0..1, y up), c = colour
import React, { useLayoutEffect, useRef } from "react";
import { continueRender, delayRender, staticFile } from "remotion";
import { A, VP } from "./Kit";
import { LIB, CINE } from "./CineGL";
export const CINEDEV = Object.keys(CINE);
let W = 1920, HH = 1080; const TV = () => HH > W;
type Set4 = { tex: WebGLTexture[] };
let gl: WebGL2RenderingContext, cv: HTMLCanvasElement, fbo: { f: WebGLFramebuffer; t: WebGLTexture }[] = [];
const progs = new Map<string, WebGLProgram>(), sets = new Map<string, Set4>(), imgs = new Map<string, Promise<HTMLImageElement>>();
const VS = `#version 300 es
in vec2 a;out vec2 uv;void main(){uv=a*.5+.5;gl_Position=vec4(a,0.,1.);}`;
const BRIGHT = `#version 300 es
precision highp float;in vec2 uv;out vec4 o;uniform sampler2D A;void main(){vec3 s=vec3(0.);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)s+=min(texture(A,uv+vec2(i,j)/vec2(960.,540.)).rgb,vec3(6.));s/=9.;float l=max(s.r,max(s.g,s.b));o=vec4(s*smoothstep(1.02,2.1,l),1.);}`;
const BLUR = `#version 300 es
precision highp float;in vec2 uv;out vec4 o;uniform sampler2D A;uniform vec2 L;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-14;i<=14;i++){float g=exp(-float(i*i)/70.);s+=texture(A,uv+L*float(i)).rgb*g;w+=g;}o=vec4(s/w,1.);}`;
const FINAL = `#version 300 es
precision highp float;in vec2 uv;out vec4 o;uniform sampler2D A,B;uniform float t;
void main(){vec2 d=(uv-.5)*.0016*dot(uv-.5,uv-.5)*4.;vec3 c=vec3(texture(A,uv+d).r,texture(A,uv).g,texture(A,uv-d).b)+texture(B,uv).rgb*.6;
c=max(c,0.);vec3 k=.72+.28*(1.-exp(-(c-.72)/.5));c=mix(c,k,step(.72,c));vec2 v=uv-.5;c*=1.-dot(v,v)*.55;
c+=(fract(sin(dot(uv*vec2(1920.,1920.)+fract(t)*91.,vec2(12.9898,78.233)))*43758.5453)-.5)*.028;o=vec4(c,1.);}`;
function prog(k: string, fs: string) {
  let p = progs.get(k); if (p) return p; p = gl.createProgram()!;
  for (const [ty, src] of [[gl.VERTEX_SHADER, VS], [gl.FRAGMENT_SHADER, fs]] as [number, string][]) { const s = gl.createShader(ty)!; gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(`CINE ${k}: ${gl.getShaderInfoLog(s)}`); gl.attachShader(p, s); }
  gl.bindAttribLocation(p, 0, "a"); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(`CINE ${k}: ${gl.getProgramInfoLog(p)}`); progs.set(k, p); return p;
}
function init() {
  if (gl) return; W = VP.w; HH = VP.h; cv = document.createElement("canvas"); cv.width = W; cv.height = HH; gl = cv.getContext("webgl2", { preserveDrawingBuffer: true, antialias: false, alpha: false })!; if (!gl) throw new Error("CINE: no WebGL2, render with --gl=angle");
  gl.getExtension("EXT_color_buffer_float"); gl.getExtension("OES_texture_float_linear"); const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  for (const [w, h] of [[W, HH], [W / 4, HH / 4], [W / 4, HH / 4]]) { const t = tex(); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, w, h, 0, gl.RGBA, gl.HALF_FLOAT, null); const f = gl.createFramebuffer()!; gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); fbo.push({ f, t }); }
}
function tex(wrap: number = 33071) { const t = gl.createTexture()!; gl.bindTexture(gl.TEXTURE_2D, t); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, wrap); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, wrap); return t; }
const load = (s: string) => { let p = imgs.get(s); if (!p) { p = new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error("CINE picture missing: " + s)); i.src = staticFile(s); }); imgs.set(s, p); if (imgs.size > 40) imgs.delete(imgs.keys().next().value!); } return p; };
const canvas = () => { const c = document.createElement("canvas"); c.width = W; c.height = HH; return [c, c.getContext("2d")!] as const; };
async function people(x: CanvasRenderingContext2D, figs: any[] = []) { for (const f of figs) { const i = await load(f.img), q = TV() ? f.vh ?? f.h * 0.62 : f.h, h0 = (HH * q) / 100, w0 = (h0 * i.width) / i.height, k = TV() ? Math.min(1, (W * 0.94) / w0) : 1, h = h0 * k, w = w0 * k; x.save(); x.translate((W * f.x) / 100, HH - (HH * (f.b || 0)) / 100); if (f.flip) x.scale(-1, 1); x.drawImage(i, -w / 2, -h, w, h); x.restore(); } }
async function place(x: CanvasRenderingContext2D, d: any) {
  x.fillStyle = d.color || "#1a1c2c"; x.fillRect(0, 0, W, HH); if (d.bg) { const i = await load(d.bg), s = Math.max(W / i.width, HH / i.height); x.drawImage(i, (W - i.width * s) / 2, (HH - i.height * s) / 2, i.width * s, i.height * s); }
  for (const f of d.figs || []) if ((f.b || 0) >= 1 && !f.air) { const i = await load(f.img), w = Math.min(W * 0.94, (((HH * (TV() ? f.vh ?? f.h * 0.62 : f.h)) / 100) * i.width) / i.height); x.save(); x.translate((W * f.x) / 100, HH - (HH * f.b) / 100); x.scale(1, 0.13); const g = x.createRadialGradient(0, 0, 0, 0, 0, w * 0.6); g.addColorStop(0, "rgba(10,6,20,.6)"); g.addColorStop(1, "rgba(10,6,20,0)"); x.fillStyle = g; x.fillRect(-w, -w, 2 * w, 2 * w); x.restore(); }
}
async function words(x: CanvasRenderingContext2D, d: any) {
  x.fillStyle = "#000"; x.fillRect(0, 0, W, HH); if (!d.t) return; const fs0 = d.fs || 230; for (let i = 0; i < 200 && !(await document.fonts.load(`${fs0}px ${A}`)).length; i++) await new Promise((ok) => setTimeout(ok, 50)); const L = String(d.t).split("\n").flatMap((q) => (TV() && q.length * fs0 * 0.47 > W * 1.5 && q.includes(" ") ? [q.split(" ").slice(0, Math.ceil(q.split(" ").length / 2)).join(" "), q.split(" ").slice(Math.ceil(q.split(" ").length / 2)).join(" ")] : [q])), fs = TV() ? Math.min(fs0, (W * 0.84) / Math.max(...L.map((q) => q.length * 0.5))) : fs0; x.globalCompositeOperation = "lighter"; x.font = `${fs}px ${A}`; x.textAlign = "center"; x.textBaseline = "middle"; x.lineJoin = "round"; (x as any).letterSpacing = "6px";
  L.forEach((s, i) => { const X = TV() ? d.vx ?? W / 2 : d.tx ?? 960, Y = (TV() ? d.vy ?? Math.max(380, Math.min(1200, ((d.ty ?? 250) / 1080) * 1500 + 60)) : d.ty ?? 250) + (i - (L.length - 1) / 2) * fs * 1.12; x.filter = `blur(${fs * 0.13}px)`; x.fillStyle = x.strokeStyle = "#0f0"; x.lineWidth = fs * 0.16; x.strokeText(s, X, Y); x.filter = "none"; x.strokeStyle = "#00f"; x.lineWidth = fs * 0.075; x.strokeText(s, X, Y); x.fillStyle = "#f00"; x.fillText(s, X, Y); });
}
async function prepare(key: string, d: any) {
  init(); if (sets.has(key)) return; const C = [canvas(), canvas(), canvas(), canvas()]; await place(C[0][1], d); await people(C[1][1], d.figs); await place(C[2][1], d.b || d); await people(C[2][1], (d.b || d).figs); await words(C[3][1], d); if (sets.has(key)) return;
  const T = C.map(([c], i) => { const t = tex(i === 1 || i === 3 ? gl.CLAMP_TO_EDGE : gl.MIRRORED_REPEAT); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c); c.width = c.height = 1; return t; }); sets.set(key, { tex: T });
  if (sets.size > 5) { const k = sets.keys().next().value!; sets.get(k)!.tex.forEach((q) => gl.deleteTexture(q)); sets.delete(k); }
}
const hex = (c = "#ffd27a") => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16) / 255);
function pass(p: WebGLProgram, target: number, T: WebGLTexture[], u: Record<string, number | number[]>) {
  gl.bindFramebuffer(gl.FRAMEBUFFER, target < 0 ? null : fbo[target].f); target > 0 ? gl.viewport(0, 0, W / 4, HH / 4) : gl.viewport(0, 0, W, HH); gl.useProgram(p); T.forEach((t, i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t); gl.uniform1i(gl.getUniformLocation(p, "AFBT"[T.length === 2 ? i * 2 : i]), i); });
  for (const k in u) { const l = gl.getUniformLocation(p, k), v = u[k]; if (!l) continue; typeof v === "number" ? gl.uniform1f(l, v) : v.length === 2 ? gl.uniform2f(l, v[0], v[1]) : gl.uniform3f(l, v[0], v[1], v[2]); } gl.drawArrays(gl.TRIANGLES, 0, 3);
}
function draw(key: string, d: any, t: number, c: HTMLCanvasElement) {
  const S = sets.get(key)!, p = prog(d.k, `${LIB}\n${CINE[d.k][0].replace(/texture\(F,/g, 'fg(')}\nvoid main(){vec2 u=uv;u=(u-.5)*(.985-.075*min(t,7.)/7.)+.5+.006*vec2(sin(t*1.1)+.4*sin(t*2.3),.7*cos(t*.9));o=vec4(dev(u,(u-.5)*vec2(${(W / HH).toFixed(4)},1.)),1.);}`);
  pass(p, 0, S.tex, { t, G: d.go ?? 1, L: [d.lx ?? 0.5, d.ly ?? 0.7], C: hex(d.c) }); pass(prog("_b", BRIGHT), 1, [fbo[0].t], {}); for (let i = 0; i < 2; i++) { pass(prog("_g", BLUR), 2, [fbo[1].t], { L: [(1 + i * 1.6) / 480, 0] }); pass(prog("_g", BLUR), 1, [fbo[2].t], { L: [0, (1 + i * 1.6) / 270] }); }
  pass(prog("_f", FINAL), -1, [fbo[0].t, fbo[1].t], { t }); c.getContext("2d")!.drawImage(cv, 0, 0);
}
export const CineDev: React.FC<{ d: any; t: number }> = ({ d, t }) => {
  if (!gl) { W = VP.w; HH = VP.h; }
  const ref = useRef<HTMLCanvasElement>(null), u = Math.max(0, t - (d.at || 0)), key = JSON.stringify(d);
  useLayoutEffect(() => { const c = ref.current; if (!c) return; // not on the screen now (before "at" or after "end"): nothing to draw
    if (gl && sets.has(key)) { draw(key, d, u, c); return; } const h = delayRender("cine " + d.k, { timeoutInMilliseconds: 120000 }); let live = true; prepare(key, d).then(() => { if (live) draw(key, d, u, c); continueRender(h); }).catch((e) => { continueRender(h); console.error(e); throw e; }); return () => { live = false; }; }, [key, u]);
  const e = d.end !== undefined ? Math.max(0, Math.min(1, (d.end - t) / 0.25)) : 1; return t < (d.at || 0) || e <= 0 ? null : <canvas ref={ref} width={W} height={HH} style={{ position: "absolute", inset: 0, width: W, height: HH, opacity: e }} />;
};
