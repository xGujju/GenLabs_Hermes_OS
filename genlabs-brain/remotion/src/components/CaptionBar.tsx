import React from "react";

interface WordTimestamp {
  word: string;
  start: number;
  end: number;
}

interface Props {
  wordTimestamps: WordTimestamp[];
  frame: number;
  fps: number;
}

export const CaptionBar: React.FC<Props> = ({ wordTimestamps, frame, fps }) => {
  if (wordTimestamps.length === 0) return null;

  const currentTimeSec = frame / fps;

  // Hide after all words spoken
  const lastWord = wordTimestamps[wordTimestamps.length - 1];
  if (lastWord && currentTimeSec > lastWord.end + 0.5) return null;

  // Find the currently active word index
  const activeIndex = wordTimestamps.findIndex(
    (w) => currentTimeSec >= w.start && currentTimeSec <= w.end
  );

  // Show a window of words around the active word
  const WINDOW = 5;
  const center = activeIndex >= 0 ? activeIndex : wordTimestamps.findIndex((w) => w.start > currentTimeSec);
  const start = Math.max(0, center - 2);
  const visibleWords = wordTimestamps.slice(start, start + WINDOW);

  if (visibleWords.length === 0) return null;

  return (
    <div
      style={{
        position: "absolute",
        bottom: "12%",
        left: "4%",
        right: "4%",
        display: "flex",
        flexWrap: "wrap",
        justifyContent: "center",
        gap: 8,
        backgroundColor: "rgba(0,0,0,0.55)",
        borderRadius: 12,
        padding: "12px 16px",
      }}
    >
      {visibleWords.map((w, i) => {
        const globalIndex = start + i;
        const isActive = globalIndex === activeIndex;
        return (
          <span
            key={globalIndex}
            style={{
              fontFamily: "'Noto Sans Thai', 'Sarabun', sans-serif",
              fontSize: 44,
              fontWeight: isActive ? 700 : 400,
              color: isActive ? "#FFFFFF" : "rgba(255,255,255,0.55)",
              transition: "color 0.1s",
            }}
          >
            {w.word}
          </span>
        );
      })}
    </div>
  );
};
