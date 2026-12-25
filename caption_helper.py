#!/usr/bin/env python3
"""Turn a Hindi/Hinglish story script into timed SRT captions.

Usage:
    python3 caption_helper.py script.txt --duration 40 --output captions.srt
"""
import argparse
import re
import sys


def split_lines(text, max_chars=42):
    """Split script text into short caption lines."""
    lines = []
    for raw in text.splitlines():
        raw = raw.strip()
        if not raw:
            continue
        # Split on sentence endings first
        parts = re.split(r'(?<=[.!?।])\s+', raw)
        for part in parts:
            part = part.strip()
            while len(part) > max_chars:
                cut = part.rfind(' ', 0, max_chars)
                if cut <= 0:
                    cut = max_chars
                lines.append(part[:cut].strip())
                part = part[cut:].strip()
            if part:
                lines.append(part)
    return lines


def fmt_time(seconds):
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def make_srt(lines, duration):
    if not lines:
        return ""
    # Weight each caption by its length so longer lines stay longer
    weights = [max(len(line), 8) for line in lines]
    total = sum(weights)
    out = []
    start = 0.0
    for i, (line, w) in enumerate(zip(lines, weights), 1):
        span = duration * w / total
        end = start + span
        out.append(f"{i}\n{fmt_time(start)} --> {fmt_time(end)}\n{line}\n")
        start = end
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("script", help="Text file with the story script")
    ap.add_argument("--duration", type=float, required=True,
                    help="Total video length in seconds")
    ap.add_argument("--output", default="captions.srt",
                    help="Output SRT file (default: captions.srt)")
    ap.add_argument("--max-chars", type=int, default=42,
                    help="Maximum characters per caption line")
    args = ap.parse_args()

    with open(args.script, encoding="utf-8") as f:
        text = f.read()
    lines = split_lines(text, args.max_chars)
    if not lines:
        print("No script lines found.", file=sys.stderr)
        return 1
    srt = make_srt(lines, args.duration)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(srt)
    print(f"Wrote {len(lines)} captions to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
