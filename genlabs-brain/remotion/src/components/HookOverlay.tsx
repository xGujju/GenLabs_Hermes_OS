import React from "react";
import { interpolate, spring } from "remotion";

interface Props {
  text: string;
  startFrame: number;
  endFrame: number;
  frame: number;
  fps: number;
}

export const HookOverlay: React.FC<Props> = ({
  text,
  startFrame,
  endFrame,
  frame,
  fps,
}) => {
  const localFrame = frame - startFrame;

  const entrance = spring({
    frame: localFrame,
    fps,
    config: { damping: 200 },
    durationInFrames: 20,
  });

  const opacity = interpolate(
    frame,
    [endFrame - 15, endFrame],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
  );

  const translateY = interpolate(entrance, [0, 1], [30, 0]);

  if (frame < startFrame || frame > endFrame) return null;

  return (
    <div
      style={{
        position: "absolute",
        top: "8%",
        left: "5%",
        right: "5%",
        opacity: entrance * opacity,
        transform: `translateY(${translateY}px)`,
        textAlign: "center",
      }}
    >
      <div
        style={{
          display: "inline-block",
          backgroundColor: "rgba(0,0,0,0.65)",
          borderRadius: 16,
          padding: "16px 24px",
        }}
      >
        <span
          style={{
            fontFamily: "'Noto Sans Thai', 'Sarabun', sans-serif",
            fontSize: 52,
            fontWeight: 700,
            color: "#FFFFFF",
            lineHeight: 1.3,
            textShadow: "0 2px 8px rgba(0,0,0,0.8)",
          }}
        >
          {text}
        </span>
      </div>
    </div>
  );
};
