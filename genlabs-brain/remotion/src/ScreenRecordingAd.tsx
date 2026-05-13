import React from "react";
import {
  AbsoluteFill,
  Audio,
  CalculateMetadataFunction,
  Sequence,
  Video,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { z } from "zod";
import { HookOverlay } from "./components/HookOverlay";
import { CaptionBar } from "./components/CaptionBar";
import { RevealBadge } from "./components/RevealBadge";
import { CTAOverlay } from "./components/CTAOverlay";

const wordTimestampSchema = z.object({
  word: z.string(),
  start: z.number(), // seconds
  end: z.number(),   // seconds
});

const segmentSchema = z.object({
  type: z.enum(["hook", "demo", "reveal", "cta"]),
  start_sec: z.number(),
  text: z.string(),
});

// Each keep-chunk of the original video and where it appears in the output timeline.
// outputStartSec values are cumulative (no gaps between chunks in the output).
// When videoSegments is empty, the full video plays from 0 without cuts.
const videoSegmentSchema = z.object({
  videoStartSec: z.number(),   // where this chunk starts in the source file
  videoEndSec: z.number(),     // where this chunk ends in the source file
  outputStartSec: z.number(),  // where this chunk starts in the output timeline
});

export const schema = z.object({
  videoSrc: z.string(),
  audioSrc: z.string(),
  wordTimestamps: z.array(wordTimestampSchema),
  segments: z.array(segmentSchema),
  productType: z.string(),
  audioDurationSec: z.number(),
  videoSegments: z.array(videoSegmentSchema).default([]),
});

type Props = z.infer<typeof schema>;

export const calculateMetadata: CalculateMetadataFunction<Props> = async ({
  props,
}) => {
  return {
    durationInFrames: Math.ceil(props.audioDurationSec * 30),
  };
};

export const ScreenRecordingAd: React.FC<Props> = ({
  videoSrc,
  audioSrc,
  wordTimestamps,
  segments,
  productType,
  audioDurationSec,
  videoSegments,
}) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();

  const hookSegment = segments.find((s) => s.type === "hook");
  const revealSegment = segments.find((s) => s.type === "reveal");
  const ctaSegment = segments.find((s) => s.type === "cta");

  return (
    <AbsoluteFill>
      {/* Layer 1: Screen recording — segmented to cut dead zones */}
      {videoSegments.length > 0 ? (
        videoSegments.map((seg, i) => (
          <Sequence
            key={i}
            from={Math.round(seg.outputStartSec * fps)}
            durationInFrames={Math.round((seg.videoEndSec - seg.videoStartSec) * fps)}
            layout="none"
          >
            <Video
              src={staticFile(videoSrc)}
              startFrom={Math.round(seg.videoStartSec * fps)}
              endAt={Math.round(seg.videoEndSec * fps)}
              style={{ width: "100%", height: "100%", objectFit: "cover" }}
            />
          </Sequence>
        ))
      ) : (
        <Video
          src={staticFile(videoSrc)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
          }}
        />
      )}

      {/* Layer 2: Hook overlay — first 5 seconds */}
      {hookSegment && (
        <HookOverlay
          text={hookSegment.text}
          startFrame={0}
          endFrame={5 * fps}
          frame={frame}
          fps={fps}
        />
      )}

      {/* Layer 3: Caption bar — word-synced throughout */}
      <CaptionBar
        wordTimestamps={wordTimestamps}
        frame={frame}
        fps={fps}
      />

      {/* Layer 4: Reveal badge */}
      {revealSegment && (
        <RevealBadge
          startFrame={Math.round(revealSegment.start_sec * fps)}
          frame={frame}
          fps={fps}
        />
      )}

      {/* Layer 5: CTA overlay */}
      {ctaSegment && (
        <CTAOverlay
          text={ctaSegment.text}
          startFrame={Math.round(ctaSegment.start_sec * fps)}
          endFrame={durationInFrames}
          frame={frame}
          fps={fps}
        />
      )}

      {/* Layer 6: Voiceover audio */}
      <Audio src={staticFile(audioSrc)} />
    </AbsoluteFill>
  );
};
