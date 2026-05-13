import React from "react";
import { interpolate, spring } from "remotion";

interface Props {
  text: string;
  startFrame: number;
  endFrame: number;
  frame: number;
  fps: number;
}

export const CTAOverlay: React.FC<Props> = ({
  text,
  startFrame,
  endFrame,
  frame,
  fps,
}) => {
  if (frame < startFrame) return null;

  const localFrame = frame - startFrame;

  const entrance = spring({
    frame: localFrame,
    fps,
    config: { damping: 200 },
    durationInFrames: 20,
  });

  const translateY = interpolate(entrance, [0, 1], [80, 0]);
  const opacity = interpolate(entrance, [0, 1], [0, 1]);

  return (
    <div
      style={{
        position: "absolute",
        bottom: 0,
        left: 0,
        right: 0,
        opacity,
        transform: `translateY(${translateY}px)`,
        backgroundColor: "#7C3AED", // GenLabs purple
        padding: "24px 32px 40px",
        textAlign: "center",
      }}
    >
      <div
        style={{
          fontFamily: "'Noto Sans Thai', 'Sarabun', sans-serif",
          fontSize: 40,
          fontWeight: 700,
          color: "#FFFFFF",
          lineHeight: 1.4,
        }}
      >
        {text}
      </div>
      <div
        style={{
          fontFamily: "'Noto Sans Thai', 'Sarabun', sans-serif",
          fontSize: 32,
          fontWeight: 400,
          color: "rgba(255,255,255,0.85)",
          marginTop: 8,
        }}
      >
        genlabs.in.th
      </div>
    </div>
  );
};
