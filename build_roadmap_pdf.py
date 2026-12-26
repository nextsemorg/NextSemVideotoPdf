"""Generate a rich interactive A4 PDF handbook with video screenshots and timestamped YouTube links."""

from __future__ import annotations

import subprocess
from pathlib import Path

OUT_DIR = Path(
    r"C:\Users\Manoj\nextsemorg\NextSemVideotoPdf\output\ai-engineer-roadmap-2027-stop-learning-ml-first-6-month-plan-qi95XCEGgrA"
)
HTML_PATH = OUT_DIR / "AI-Engineer-Roadmap-2027-Interactive-Handbook.html"
PDF_PATH = OUT_DIR / "AI-Engineer-Roadmap-2027-Interactive-Handbook.pdf"
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
YT_BASE = "https://www.youtube.com/watch?v=qi95XCEGgrA"


def frame_block(img_name: str, sec: int, label: str, caption: str) -> str:
    mm, ss = divmod(sec, 60)
    ts = f"{mm:02d}:{ss:02d}"
    yt_url = f"{YT_BASE}&t={sec}s"
    return (
        f'<div class="shot-card">'
        f'  <a href="{yt_url}" title="Watch at {ts}"><img src="frames/{img_name}" alt="{label}" /></a>'
        f'  <div class="shot-bar">'
        f'    <span class="shot-cap">{caption}</span>'
        f'    <a class="ts-pill" href="{yt_url}">&#9654; Watch at {ts}</a>'
        f'  </div>'
        f'</div>'
    )


HTML_CONTENT = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>AI Engineer Roadmap 2027 — Rich Interactive A4 Handbook</title>
<style>
  @page {{
    size: A4 portrait;
    margin: 12mm 12mm 14mm 16mm;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    color: #1e293b;
    line-height: 1.45;
    font-size: 9.8pt;
    margin: 0;
  }}
  a {{ color: #5b21b6; text-decoration: none; font-weight: 600; }}
  a:hover {{ text-decoration: underline; }}
  .cover {{
    border: 2px solid #5b21b6;
    border-radius: 10px;
    padding: 14px 18px;
    background: #f8f5ff;
    margin-bottom: 12px;
  }}
  .badge {{
    display: inline-block;
    background: #5b21b6;
    color: #fff;
    font-size: 8pt;
    font-weight: 700;
    padding: 3px 9px;
    border-radius: 999px;
    letter-spacing: 0.04em;
    text-transform: uppercase;
  }}
  h1 {{ margin: 6px 0 4px; font-size: 18.5pt; color: #0f172a; line-height: 1.2; }}
  .subtitle {{ color: #475569; font-size: 9.8pt; margin: 0 0 8px; }}
  .meta-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    font-size: 8.8pt;
    color: #334155;
    border-top: 1px solid #ddd6fe;
    padding-top: 6px;
  }}
  .toc {{
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 10px 14px;
    background: #ffffff;
    margin-bottom: 12px;
    break-inside: avoid;
  }}
  .toc h2 {{ margin: 0 0 6px; font-size: 11pt; color: #5b21b6; border: none; padding: 0; }}
  .toc-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4px 14px;
    font-size: 9pt;
  }}
  h2 {{
    font-size: 12.5pt;
    color: #0f172a;
    border-bottom: 2px solid #5b21b6;
    padding-bottom: 3px;
    margin: 14px 0 8px;
    break-after: avoid;
  }}
  h3 {{ font-size: 10.2pt; color: #4c1d95; margin: 8px 0 3px; break-after: avoid; }}
  p {{ margin: 4px 0; }}
  ul, ol {{ margin: 4px 0 6px 18px; padding: 0; }}
  li {{ margin-bottom: 2px; }}
  .shot-card {{
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    overflow: hidden;
    background: #0f172a;
    margin: 6px 0 8px;
    break-inside: avoid;
  }}
  .shot-card img {{
    display: block;
    width: 100%;
    max-height: 70mm;
    object-fit: cover;
  }}
  .shot-bar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    padding: 5px 10px;
    background: #1e293b;
    color: #e2e8f0;
    font-size: 8.5pt;
  }}
  .shot-cap {{ font-weight: 600; }}
  .ts-pill {{
    display: inline-block;
    background: #dc2626;
    color: #ffffff !important;
    padding: 2px 8px;
    border-radius: 999px;
    font-size: 8pt;
    font-weight: 700;
    white-space: nowrap;
  }}
  .card {{
    border: 1px solid #cbd5e1;
    border-radius: 8px;
    padding: 9px 12px;
    margin-bottom: 8px;
    background: #ffffff;
    break-inside: avoid;
  }}
  .card-accent {{ border-left: 4px solid #5b21b6; background: #faf8ff; }}
  .card-warn {{ border-left: 4px solid #dc2626; background: #fef2f2; }}
  .card-ok {{ border-left: 4px solid #059669; background: #ecfdf5; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 6px 0 10px;
    font-size: 9pt;
    break-inside: avoid;
  }}
  th, td {{
    border: 1px solid #cbd5e1;
    padding: 5px 7px;
    text-align: left;
    vertical-align: top;
  }}
  th {{ background: #ede9fe; color: #3b0764; font-weight: 700; }}
  code {{
    font-family: Consolas, monospace;
    background: #f1f5f9;
    padding: 1px 4px;
    border-radius: 3px;
    font-size: 8.8pt;
  }}
  .check-item {{ list-style: none; margin-left: -14px; }}
  .box {{
    display: inline-block;
    width: 10px;
    height: 10px;
    border: 1.5px solid #475569;
    border-radius: 2px;
    margin-right: 6px;
    vertical-align: -1px;
  }}
  .page-break {{ page-break-before: always; }}
  .footer-note {{
    margin-top: 10px;
    font-size: 8.2pt;
    color: #64748b;
    text-align: center;
    border-top: 1px solid #e2e8f0;
    padding-top: 6px;
  }}
</style>
</head>
<body>

<div class="cover">
  <span class="badge">NextSem Rich Video-to-PDF Handbook</span>
  <h1>AI Engineer Roadmap 2027: Stop Learning ML First (6-Month Plan)</h1>
  <p class="subtitle">Includes Real Video Screenshots with Clickable YouTube Timestamp Links, 4-Layer Blueprint &amp; 180-Day Checklist</p>
  <div class="meta-row">
    <span><strong>Source Video:</strong> <a href="{YT_BASE}">youtube.com/watch?v=qi95XCEGgrA</a></span>
    <span><strong>Daily Effort:</strong> 2–3 focused hours/day</span>
    <span><strong>Layout:</strong> A4 Portrait (16mm Spiral Gutter)</span>
  </div>
</div>

<div class="toc">
  <h2>Interactive Table of Contents (Click to Jump)</h2>
  <div class="toc-grid">
    <a href="#sec-intro">1. Why 90% Roadmaps Fail (00:15)</a>
    <a href="#sec-layer3">6. Layer 3: AI Agents &amp; MCP (17:50)</a>
    <a href="#sec-track">2. ML Researcher vs AI Engineer (02:05)</a>
    <a href="#sec-layer4">7. Layer 4: Evals &amp; LLMOps (23:10)</a>
    <a href="#sec-salary">3. India Salary Reality 2027 (05:35)</a>
    <a href="#sec-projects">8. Portfolio: Delete 3, Build 3 (27:30)</a>
    <a href="#sec-layer1">4. Layer 1: Prod Python &amp; What to Skip (06:30)</a>
    <a href="#sec-plan">9. 6-Month Execution Checklist (29:45)</a>
    <a href="#sec-layer2">5. Layer 2: LLM &amp; Production RAG (10:20)</a>
  </div>
</div>

<h2 id="sec-intro">1. Why 90% of AI Roadmaps Fail in 2027</h2>
{frame_block("frame_01_15s.jpg", 15, "Intro", "Why 2021 ML roadmaps burn out students")}
<div class="card card-warn">
  <p>Linear algebra, calculus, TensorFlow, and the Kaggle Titanic dataset are the <strong>outdated 2021 ML roadmap</strong>. Students burn out in 3 months or only build generic "Chat with PDF" wrappers that fail interviews.</p>
</div>

<h2 id="sec-track">2. AI Engineer vs ML Engineer (2 Career Tracks)</h2>
{frame_block("frame_02_125s.jpg", 125, "Tracks", "Engine Builder (ML Researcher) vs Car Builder (AI Engineer)")}
<div class="card card-accent">
  <ul>
    <li><strong>Track 1 — ML Researcher:</strong> Builds Frontier Models (OpenAI, Anthropic, Google, xAI — ~10–15 companies). Requires PyTorch, CUDA, distributed training, heavy math, Masters/PhD.</li>
    <li><strong>Track 2 — AI Engineer:</strong> Takes frontier/open models and builds reliable production software &amp; agents. <strong>10x more job openings</strong> in 2027.</li>
  </ul>
</div>

<div class="page-break"></div>

<h2 id="sec-salary">3. AI Engineer Salary Reality in India</h2>
{frame_block("frame_03_335s.jpg", 335, "Salary", "India AI Engineer compensation tiers (6–50 LPA)")}
<div class="card">
  <p><strong>Freshers (Service / Mid-Tier):</strong> 6–12 LPA &nbsp;|&nbsp; <strong>Funded Startups (BLR/HYD/NCR):</strong> up to 20 LPA &nbsp;|&nbsp; <strong>Top Startups:</strong> 30–50 LPA for engineers who ship reliable production AI systems.</p>
</div>

<h2 id="sec-layer1">4. Layer 1: Production Python &amp; What to Skip (Month 1)</h2>
{frame_block("frame_04_390s.jpg", 390, "Layer 1", "Production Python, FastAPI, Postgres + pgvector, Git, Linux, Docker")}
<div class="card">
  <ul>
    <li><strong>Learn:</strong> <code>uv</code> virtualenvs, <code>async</code>/<code>await</code> (150+ parallel API calls), Type Hints + <strong>Pydantic</strong> (structured JSON), <strong>FastAPI</strong>, SQL + <strong>PostgreSQL (pgvector)</strong>, <strong>Git</strong>, <strong>Linux</strong>, and <strong>Docker</strong>.</li>
    <li><strong>SKIP:</strong> TensorFlow, eigenvalues/eigenvectors, deep calculus, and 600–1000 LeetCode grinds.</li>
  </ul>
</div>

<div class="page-break"></div>

<h2 id="sec-layer2">5. Layer 2: LLM Internals, Context Engineering &amp; Production RAG</h2>
{frame_block("frame_05_620s.jpg", 620, "Layer 2", "Context Engineering, Hybrid Search (BM25 + Vector) & Re-ranking")}
<div class="card">
  <ul>
    <li><strong>LLM Internals:</strong> Tokenization, Transformer/Attention basics, Context Window, Temperature, Token Economics.</li>
    <li><strong>Context Engineering:</strong> What/how much context to feed + <strong>Prompt Caching</strong> to cut repeated API cost.</li>
    <li><strong>Production RAG:</strong> Semantic/document-aware chunking, <strong>Hybrid Search (Vector + BM25)</strong> for exact IDs/numbers, <strong>Cross-Encoder Re-ranking</strong> (top 20), <strong>Citations (doc + line #)</strong> &amp; <em>"I don't know"</em> fallback.</li>
    <li><strong>Smart Models:</strong> Route simple tasks via Decisions API or local <strong>Ollama</strong> open-weight models instead of burning Frontier API credits.</li>
  </ul>
</div>

<h2 id="sec-layer3">6. Layer 3: Autonomous AI Agents, LangGraph &amp; MCP</h2>
{frame_block("frame_06_1070s.jpg", 1070, "Layer 3", "Pure Python Agent Loop, LangGraph/PydanticAI & MCP Server")}
<div class="card card-ok">
  <ol>
    <li><strong>Pure Python Loop:</strong> Build a <code>while True</code> tool-calling loop with <code>if-else</code> exit logic before touching frameworks.</li>
    <li><strong>Stateful Orchestration:</strong> Master <strong>LangGraph</strong> / <strong>PydanticAI</strong> with retries, max-step limits &amp; <strong>Human-in-the-Loop</strong> checkpoints.</li>
    <li><strong>MCP (Model Context Protocol):</strong> The <em>"USB-C of AI"</em> — expose your tools (Drive, Postgres, GitHub) as an MCP server.</li>
  </ol>
</div>

<div class="page-break"></div>

<h2 id="sec-layer4">7. Layer 4: Evals, Guardrails &amp; LLMOps (The 95% Filter)</h2>
{frame_block("frame_07_1390s.jpg", 1390, "Layer 4", "Automated Evals (DeepEval/Ragas), LangSmith, Guardrails & LoRA")}
<div class="card">
  <ul>
    <li><strong>No "Vibe Checking":</strong> Build automated evals (50–60 tricky questions) measuring Relevance, Faithfulness &amp; Tool Accuracy (<strong>DeepEval</strong>, <strong>Ragas</strong>).</li>
    <li><strong>LLMOps &amp; Guardrails:</strong> Track latency/cost in <strong>LangSmith</strong>; block PII (Aadhaar/SSN); auto-failover across LLM providers.</li>
    <li><strong>LoRA / QLoRA:</strong> Use fine-tuning only for strict domain style or small local models (90% of cases, RAG + Context Engineering wins).</li>
  </ul>
</div>

<h2 id="sec-projects">8. Portfolio Projects: Delete These 3, Build These 3</h2>
{frame_block("frame_08_1650s.jpg", 1650, "Projects", "Delete Chat-with-PDF clones; Build Hybrid RAG, MCP & Capstone")}
<table>
  <thead>
    <tr><th>Delete from Resume</th><th>Build Instead (3 Production Systems)</th></tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <ul>
          <li>"Chat with PDF" Streamlit wrapper</li>
          <li>Simple Gemini/ChatGPT UI clone</li>
          <li>AI Poem / Song / Weather app</li>
        </ul>
      </td>
      <td>
        <ol>
          <li><strong>Project 1:</strong> Production Hybrid RAG (Vector + BM25 + Re-rank + Citations) + <strong>Eval Scoreboard on GitHub README</strong>.</li>
          <li><strong>Project 2:</strong> Custom <strong>MCP Server</strong> + Agent performing real actions.</li>
          <li><strong>Project 3 (Capstone):</strong> Messy real workflow (e.g., Automated Resume Screener) deployed with <strong>FastAPI + Docker</strong> &amp; <strong>no login gate</strong>.</li>
        </ol>
      </td>
    </tr>
  </tbody>
</table>

<div class="page-break"></div>

<h2 id="sec-plan">9. Exact 6-Month (180-Day) Execution Checklist</h2>
{frame_block("frame_09_1785s.jpg", 1785, "6-Month Plan", "Month 1 to Month 6 Execution Plan (2-3 hrs/day)")}
<div class="card">
  <ul>
    <li class="check-item"><span class="box"></span><strong>Month 1:</strong> Production Python (<code>uv</code>, <code>async</code>, Pydantic, FastAPI, PostgreSQL/<code>pgvector</code>, Git, Linux, Docker).</li>
    <li class="check-item"><span class="box"></span><strong>Month 2:</strong> LLM Internals, Context Engineering, Prompt Caching &amp; <strong>Project 1 (Hybrid RAG + Evals)</strong>.</li>
    <li class="check-item"><span class="box"></span><strong>Months 3–4:</strong> Pure Python Agent Loop, LangGraph, PydanticAI, Human-in-the-Loop &amp; <strong>Project 2 (MCP Server)</strong>.</li>
    <li class="check-item"><span class="box"></span><strong>Month 5:</strong> Automated Evals (DeepEval/Ragas), LangSmith, Guardrails, Cost Optimization &amp; LoRA basics.</li>
    <li class="check-item"><span class="box"></span><strong>Month 6:</strong> Deploy <strong>Project 3 (Capstone)</strong> live with FastAPI + Docker, post LinkedIn/X demos &amp; apply!</li>
  </ul>
</div>

<div class="footer-note">
  Generated by <strong>NextSemVideotoPdf</strong> • Click any screenshot or red <strong>&#9654; Watch at MM:SS</strong> badge to jump directly to that exact moment in YouTube.
</div>

</body>
</html>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    HTML_PATH.write_text(HTML_CONTENT, encoding="utf-8")

    cmd = [
        CHROME_EXE,
        "--headless=new",
        "--disable-gpu",
        f"--print-to-pdf={PDF_PATH}",
        "--no-pdf-header-footer",
        HTML_PATH.as_uri(),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"Chrome PDF generation failed: {proc.stderr}")
    print(f"Rich PDF generated: {PDF_PATH} ({PDF_PATH.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
