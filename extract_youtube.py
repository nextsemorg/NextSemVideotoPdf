"""Extract clean spoken transcript and an actionable Markdown guide from a YouTube video."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_YTDLP = Path(r"D:\Videos\FreeDownloadManager\yt-dlp.exe")


def find_ytdlp() -> str:
    """Return the path to yt-dlp executable."""
    if DEFAULT_YTDLP.exists():
        return str(DEFAULT_YTDLP)
    found = shutil.which("yt-dlp")
    if found:
        return found
    raise FileNotFoundError(
        "yt-dlp not found at D:\\Videos\\FreeDownloadManager\\yt-dlp.exe or on PATH."
    )


def slugify(text: str, max_len: int = 60) -> str:
    """Convert a video title into a safe folder name."""
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return (cleaned[:max_len].strip("-")) or "youtube-video"


def parse_vtt_to_lines(vtt_path: Path) -> list[str]:
    """Parse a WebVTT subtitle file into deduplicated, readable text lines."""
    raw = vtt_path.read_text(encoding="utf-8", errors="replace")
    lines: list[str] = []
    seen_recent: list[str] = []

    for raw_line in raw.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
            continue
        if "-->" in line or re.fullmatch(r"\d+", line):
            continue

        # Strip inline VTT tags (<00:00:01.000>, <c>, etc.) and decode HTML entities
        line = re.sub(r"<[^>]+>", "", line)
        line = html.unescape(line).strip()
        if not line:
            continue

        # Auto-captions repeat the previous line as a rolling window; deduplicate
        if line in seen_recent:
            continue
        if lines and line.startswith(lines[-1]):
            lines[-1] = line
        else:
            lines.append(line)

        seen_recent.append(line)
        if len(seen_recent) > 4:
            seen_recent.pop(0)

    return lines


def extract_video(url: str, langs: str, out_root: Path) -> dict[str, str]:
    """Download subtitles for a YouTube URL and write transcript + action-guide files."""
    ytdlp = find_ytdlp()

    with tempfile.TemporaryDirectory(prefix="ns_yt_") as tmp_dir:
        tmp_path = Path(tmp_dir)
        cmd = [
            ytdlp,
            "--no-simulate",
            "--skip-download",
            "--write-subs",
            "--write-auto-subs",
            "--sub-langs",
            langs,
            "--sub-format",
            "vtt",
            "--print",
            "%(id)s\t%(title)s",
            "-o",
            str(tmp_path / "%(id)s.%(ext)s"),
        ]
        if shutil.which("node"):
            cmd.extend(["--js-runtimes", "node"])
        cmd.append(url)
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if proc.returncode != 0:
            raise RuntimeError(f"yt-dlp failed:\n{proc.stderr.strip() or proc.stdout.strip()}")

        meta_line = next((ln for ln in proc.stdout.splitlines() if "\t" in ln), "")
        video_id, title = meta_line.split("\t", 1) if meta_line else ("video", "YouTube Video")

        vtt_files = sorted(tmp_path.glob("*.vtt"))
        if not vtt_files:
            raise RuntimeError(
                f"No subtitles/transcript found for '{title}' ({url}) in languages: {langs}"
            )

        # Prefer manual English/Hindi subs if multiple exist, otherwise first available
        chosen_vtt = vtt_files[0]
        lines = parse_vtt_to_lines(chosen_vtt)
        transcript_text = "\n".join(lines)

        folder = out_root / f"{slugify(title)}-{video_id}"
        folder.mkdir(parents=True, exist_ok=True)

        transcript_file = folder / "transcript.txt"
        transcript_file.write_text(transcript_text + "\n", encoding="utf-8")

        guide_file = folder / "action-guide.md"
        guide_md = (
            f"# {title}\n\n"
            f"- **Source URL:** {url}\n"
            f"- **Subtitle File Used:** `{chosen_vtt.name}`\n"
            f"- **Total Spoken Lines:** {len(lines)}\n\n"
            f"## Full Spoken Transcript\n\n"
            f"{transcript_text}\n"
        )
        guide_file.write_text(guide_md, encoding="utf-8")

        return {
            "video_id": video_id,
            "title": title,
            "subtitle": chosen_vtt.name,
            "lines": str(len(lines)),
            "transcript_path": str(transcript_file),
            "guide_path": str(guide_file),
        }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract spoken transcript & action guide from a YouTube video."
    )
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "--langs",
        default="en,en-IN,hi",
        help="Comma-separated subtitle languages to try (default: en,en-IN,hi)",
    )
    parser.add_argument(
        "--out",
        default=str(Path(__file__).resolve().parent / "output"),
        help="Output root folder (default: ./output)",
    )
    parser.add_argument("--json", action="store_true", help="Print result as JSON")
    args = parser.parse_args()

    result = extract_video(args.url, args.langs, Path(args.out))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Title      : {result['title']}")
        print(f"Lines      : {result['lines']}")
        print(f"Transcript : {result['transcript_path']}")
        print(f"Guide      : {result['guide_path']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
