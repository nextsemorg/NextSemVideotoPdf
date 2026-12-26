# NextSemVideotoPdf

Tool & pipeline to extract YouTube video transcripts, spoken instructions, and generate structured study / action guides.

## Quick Start

1. Make sure Python 3.10+ and `yt-dlp` (`D:\Videos\FreeDownloadManager\yt-dlp.exe` or on `PATH`) are available.
2. Run the extractor on any YouTube video URL:
   ```powershell
   python extract_youtube.py "https://www.youtube.com/watch?v=VIDEO_ID"
   ```
3. Outputs are saved inside `output/<video-title-id>/`:
   - `transcript.txt` — Clean spoken text (timestamps & duplicate rolling lines removed)
   - `action-guide.md` — Markdown file ready to read or pass to an AI assistant to follow the instructions spoken in the video.

### Options
- `--langs en,hi` — Choose subtitle languages (default: `en,en-IN,hi`)
- `--json` — Print output paths and metadata as JSON
