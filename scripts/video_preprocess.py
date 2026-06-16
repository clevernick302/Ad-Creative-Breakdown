#!/usr/bin/env python3
"""Preprocess video ads for creative teardown.

Outputs:
- metadata.json
- audio.wav
- frames/frame_XX_<timestamp>.jpg
- transcript.md
- review_notes.md
"""

from __future__ import annotations

import argparse
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )


def require_binary(name: str) -> str:
    script_dir = Path(__file__).resolve().parent
    local_candidates = [
        script_dir.parent / "bin" / name,
        script_dir.parent / "bin" / f"{name}.exe",
        script_dir / "bin" / name,
        script_dir / "bin" / f"{name}.exe",
    ]
    for candidate in local_candidates:
        if candidate.exists():
            return str(candidate)
    path = shutil.which(name)
    if not path:
        raise RuntimeError(f"Missing required binary: {name}")
    return path


def probe_video(ffprobe: str, video: Path) -> dict:
    cmd = [
        ffprobe,
        "-v",
        "error",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(video),
    ]
    result = run(cmd)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "ffprobe failed")
    data = json.loads(result.stdout)
    fmt = data.get("format", {})
    streams = data.get("streams", [])
    video_stream = next((s for s in streams if s.get("codec_type") == "video"), {})
    audio_stream = next((s for s in streams if s.get("codec_type") == "audio"), {})
    duration = float(fmt.get("duration") or video_stream.get("duration") or 0)
    return {
        "source": str(video),
        "duration_seconds": duration,
        "format": fmt.get("format_name"),
        "size_bytes": int(fmt.get("size", 0)) if fmt.get("size") else None,
        "video": {
            "codec": video_stream.get("codec_name"),
            "width": video_stream.get("width"),
            "height": video_stream.get("height"),
            "fps": video_stream.get("r_frame_rate"),
        },
        "audio": {
            "codec": audio_stream.get("codec_name"),
            "sample_rate": audio_stream.get("sample_rate"),
            "channels": audio_stream.get("channels"),
        },
    }


def extract_audio(ffmpeg: str, video: Path, audio_path: Path) -> bool:
    cmd = [
        ffmpeg,
        "-y",
        "-i",
        str(video),
        "-vn",
        "-acodec",
        "pcm_s16le",
        "-ar",
        "16000",
        "-ac",
        "1",
        str(audio_path),
    ]
    result = run(cmd)
    return result.returncode == 0 and audio_path.exists()


def frame_timestamps(duration: float, count: int) -> list[float]:
    if duration <= 0:
        return [0.0]
    count = max(1, min(count, 8))
    anchor_ratios = [0.02, 0.10, 0.35, 0.65, 0.90, 0.20, 0.50, 0.78]
    timestamps: list[float] = []
    for ratio in anchor_ratios[:count]:
        ts = duration * ratio
        ts = min(max(ts, 0.05), max(0.05, duration - 0.05))
        if all(abs(ts - existing) > 0.4 for existing in timestamps):
            timestamps.append(ts)
    while len(timestamps) < count:
        fallback = duration * (len(timestamps) + 1) / (count + 1)
        timestamps.append(min(max(fallback, 0.05), max(0.05, duration - 0.05)))
    return sorted(timestamps)


def extract_frames(ffmpeg: str, video: Path, frames_dir: Path, duration: float, count: int) -> list[dict]:
    frames_dir.mkdir(parents=True, exist_ok=True)
    frames: list[dict] = []
    for idx, ts in enumerate(frame_timestamps(duration, count), start=1):
        stamp = f"{ts:06.2f}".replace(".", "p")
        out = frames_dir / f"frame_{idx:02d}_{stamp}s.jpg"
        cmd = [
            ffmpeg,
            "-y",
            "-ss",
            f"{ts:.3f}",
            "-i",
            str(video),
            "-frames:v",
            "1",
            "-q:v",
            "2",
            str(out),
        ]
        result = run(cmd)
        if result.returncode == 0 and out.exists():
            frames.append({"index": idx, "timestamp_seconds": round(ts, 3), "path": str(out)})
    return frames


def transcribe_audio(audio_path: Path, mode: str) -> tuple[str, str]:
    if mode == "none":
        return "Transcription skipped.", "skipped"
    if not audio_path.exists():
        return "No extracted audio file was available for transcription.", "no_audio"

    skill_dir = Path(__file__).resolve().parent.parent
    cache_dir = skill_dir / "cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("HF_HOME", str(cache_dir / "huggingface"))
    os.environ.setdefault("XDG_CACHE_HOME", str(cache_dir / "xdg"))
    os.environ.setdefault("WHISPER_CACHE", str(cache_dir / "whisper"))

    try:
        from faster_whisper import WhisperModel  # type: ignore

        model = WhisperModel("base", device="cpu", compute_type="int8")
        segments, info = model.transcribe(str(audio_path), vad_filter=True)
        lines = []
        for seg in segments:
            lines.append(f"[{seg.start:.2f}-{seg.end:.2f}] {seg.text.strip()}")
        header = f"Detected language: {getattr(info, 'language', 'unknown')}"
        return header + "\n\n" + "\n".join(lines), "faster_whisper"
    except Exception as faster_error:
        try:
            import whisper  # type: ignore

            model = whisper.load_model("base")
            result = model.transcribe(str(audio_path))
            lines = []
            for seg in result.get("segments", []):
                lines.append(f"[{seg['start']:.2f}-{seg['end']:.2f}] {seg['text'].strip()}")
            return "\n".join(lines) or result.get("text", "").strip(), "whisper"
        except Exception as whisper_error:
            msg = (
                "Automatic transcription unavailable.\n\n"
                f"- faster_whisper error: {faster_error}\n"
                f"- whisper error: {whisper_error}\n\n"
                "Use the extracted audio.wav with a transcription service, then rerun the ad teardown with the transcript."
            )
            return msg, "unavailable"


def write_review_notes(output: Path, metadata: dict, frames: list[dict], transcript_status: str) -> None:
    rows = "\n".join(
        f"| {item['index']} | {item['timestamp_seconds']} | `{item['path']}` | | | | |"
        for item in frames
    )
    text = f"""# Video Ad Review Notes

## Metadata

- Source: `{metadata.get("source")}`
- Duration: {metadata.get("duration_seconds")} seconds
- Size: {metadata.get("video", {}).get("width")}x{metadata.get("video", {}).get("height")}
- Transcript status: {transcript_status}

## Key Frames

| # | Time | File | Visual description | Creative job | Claim/proof shown | Risk/notes |
|---|---:|---|---|---|---|---|
{rows}

## Timeline Questions

1. What appears in the first frame?
2. When is the product first visible?
3. When is the main promise stated?
4. What proof is shown before the CTA?
5. Which frame carries the offer or CTA?
6. What must the landing page confirm immediately?
"""
    (output / "review_notes.md").write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract audio, key frames, metadata, and optional transcript from a video ad.")
    parser.add_argument("video", help="Path to the video file")
    parser.add_argument("--output", "-o", default=None, help="Output folder. Defaults to <video_stem>_creative_extract")
    parser.add_argument("--frames", type=int, default=5, help="Number of key-position frames to extract")
    parser.add_argument("--transcribe", choices=["auto", "none"], default="auto", help="Try local transcription or skip it")
    args = parser.parse_args()

    video = Path(args.video).expanduser().resolve()
    if not video.exists():
        print(f"Video not found: {video}", file=sys.stderr)
        return 2

    output = Path(args.output).expanduser().resolve() if args.output else video.with_name(f"{video.stem}_creative_extract")
    output.mkdir(parents=True, exist_ok=True)

    try:
        ffmpeg = require_binary("ffmpeg")
        ffprobe = require_binary("ffprobe")
    except RuntimeError as exc:
        (output / "README_MISSING_DEPENDENCY.md").write_text(
            f"# Video preprocessing could not run\n\n{exc}\n\nInstall ffmpeg and ffprobe, then rerun this script.\n",
            encoding="utf-8",
        )
        print(str(exc), file=sys.stderr)
        return 3

    metadata = probe_video(ffprobe, video)
    (output / "metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")

    audio_path = output / "audio.wav"
    audio_ok = extract_audio(ffmpeg, video, audio_path)
    frames = extract_frames(ffmpeg, video, output / "frames", float(metadata.get("duration_seconds") or 0), args.frames)

    transcript, transcript_status = transcribe_audio(audio_path, args.transcribe if audio_ok else "none")
    (output / "transcript.md").write_text(f"# Transcript\n\nStatus: {transcript_status}\n\n{transcript}\n", encoding="utf-8")

    manifest = {
        "metadata": metadata,
        "audio_path": str(audio_path) if audio_ok else None,
        "frames": frames,
        "transcript_path": str(output / "transcript.md"),
        "transcript_status": transcript_status,
    }
    (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    write_review_notes(output, metadata, frames, transcript_status)

    print(json.dumps({"output": str(output), "frames": len(frames), "transcript_status": transcript_status}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
