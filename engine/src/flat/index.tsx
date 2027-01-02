import "./localfonts";
import React from "react";
import { Composition, registerRoot } from "remotion";
import { Flat, Sheet, Sheet3, Video } from "./Flat";
const empty: Video = { fps: 30, scenes: [{ d: 1 }] };
registerRoot(() => (<>
  <Composition id="Flat" component={Flat as any} width={1920} height={1080} fps={30} durationInFrames={30} defaultProps={{ video: empty }}
    calculateMetadata={({ props }: any) => ({ ...(props.video.format === "9:16" ? { width: 1080, height: 1920 } : {}), fps: props.video.fps, durationInFrames: Math.round(props.video.scenes.reduce((a: number, s: any) => a + s.d, 0) * props.video.fps) })} />
  <Composition id="Sheet3" component={Sheet3 as any} width={1920} height={1080} fps={30} durationInFrames={30} defaultProps={{ video: empty }} calculateMetadata={({ props }: any) => ({ ...(props.video.format === "9:16" ? { width: 1080, height: 1920 } : {}), durationInFrames: props.video.scenes.length * 3 })} />
  <Composition id="Sheet" component={Sheet as any} width={1920} height={1080} fps={30} durationInFrames={30} defaultProps={{ video: empty }} calculateMetadata={({ props }: any) => ({ ...(props.video.format === "9:16" ? { width: 1080, height: 1920 } : {}), durationInFrames: props.video.scenes.length * 2 })} />
</>));
