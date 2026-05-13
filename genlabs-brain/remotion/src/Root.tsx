import React from "react";
import { Composition } from "remotion";
import { ScreenRecordingAd, schema, calculateMetadata } from "./ScreenRecordingAd";

export const Root: React.FC = () => {
  return (
    <Composition
      id="ScreenRecordingAd"
      component={ScreenRecordingAd}
      durationInFrames={1800}
      fps={30}
      width={1080}
      height={1920}
      schema={schema}
      calculateMetadata={calculateMetadata}
      defaultProps={{
        videoSrc: "recording.mp4",
        audioSrc: "public/voiceover.mp3",
        wordTimestamps: [],
        segments: [],
        productType: "product",
        audioDurationSec: 60,
        videoSegments: [],
      }}
    />
  );
};
