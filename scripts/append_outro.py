#!/usr/bin/env python3
"""
Normalizes ./subscribe.mov (3576x2160 60fps Dolby Vision HDR, 2.29s) to match
1920x1080 30fps SDR (yuv420p, bt709, 48kHz stereo AAC) and appends it to any
final_1080p.mp4 video cleanly.

Usage:
  python3 scripts/append_outro.py <video_path> [outro_mov_path]
"""
import os
import subprocess
import sys


def ensure_normalized_outro(mov_path="subscribe.mov", cache_path="assets/subscribe_1080p_16x9.mp4"):
    os.makedirs(os.path.dirname(cache_path), exist_ok=True)
    if os.path.exists(cache_path) and os.path.getmtime(cache_path) >= os.path.getmtime(mov_path):
        return cache_path
    vf = (
        "scale=1920:1080:force_original_aspect_ratio=decrease,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black,"
        "fps=30,format=yuv420p"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", mov_path,
            "-vf", vf,
            "-c:v", "libopenh264", "-b:v", "6M",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k",
            cache_path,
        ],
        check=True,
    )
    return cache_path


def append_outro(video_path, mov_path="subscribe.mov"):
    outro_mp4 = ensure_normalized_outro(mov_path)
    tmp_out = video_path + ".with_outro.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", video_path,
            "-i", outro_mp4,
            "-filter_complex", "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]",
            "-map", "[v]", "-map", "[a]",
            "-c:v", "libopenh264", "-b:v", "6M",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k",
            tmp_out,
        ],
        check=True,
    )
    os.replace(tmp_out, video_path)
    print(f"Appended {outro_mp4} to {video_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        ensure_normalized_outro()
        print("Prepared assets/subscribe_1080p_16x9.mp4")
    else:
        append_outro(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "subscribe.mov")
