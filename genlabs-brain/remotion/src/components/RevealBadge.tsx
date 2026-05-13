import React from "react";
import { interpolate, spring } from "remotion";

interface Props {
  startFrame: number;
  frame: number;
  fps: number;
}

export const RevealBadge: React.FC<Props> = ({ startFrame, frame, fps }) => {
  if (frame < startFrame) return null;

  const localFrame = frame - startFrame;

  const scale = spring({
    frame: localFrame,
    fps,
    config: { damping: 12, stiffness: 200 },
    durationInFrames: 25,
  });

  const opacity = interpolate(localFrame, [0, 10], [0, 1], {
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        position: "absolute",
        top: "40%",
        left: "50%",
        transform: `translateX(-50%) translateY(-50%) scale(${scale})`,
        opacity,
        textAlign: "center",
      }}
    >
      <div
        style={{
          backgroundColor: "rgba(0,0,0,0.75)",
          border: "2px solid rgba(255,255,255,0.3)",
          borderRadius: 20,
          padding: "20px 36px",
        }}
      >
        <div
          style={{
            fontFamily: "'Noto Sans Thai', 'Sarabun', sans-serif",
            fontSize: 56,
            fontWeight: 800,
            color: "#FFFFFF",
            lineHeight: 1.2,
          }}
        >
          500+ สไตล์
        </div>
        <div
          style={{
            fontFamily: "'Noto Sans Thai', 'Sarabun', sans-serif",
            fontSize: 36,
            fontWeight: 400,
            color: "rgba(255,255,255,0.85)",
            marginTop: 8,
          }}
        >
          ใน 1 นาที
        </div>
      </div>
    </div>
  );
};
