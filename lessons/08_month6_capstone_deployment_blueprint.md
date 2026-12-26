# Lesson 08 (Month 6 • Capstone & Hiring): Live Deployment & Resume Audit

**Video Timestamp:** https://www.youtube.com/watch?v=qi95XCEGgrA&t=1650s

## 1. Resume Audit: Delete 3, Build 3
- **DELETE:** Generic "Chat with PDF" Streamlit wrapper, simple OpenAI/Gemini UI clone, AI poem/song/weather generators.
- **BUILD:**
  1. **Project 1 (Layer 2):** Production Hybrid RAG (Vector + BM25 + Re-ranking + Citations) with an **Eval Scoreboard at the top of your GitHub README**.
  2. **Project 2 (Layer 3):** Custom **MCP Server** + Agent performing real actions.
  3. **Project 3 (Capstone):** Real messy workflow (e.g., *Automated Resume Screener* with custom company rules), deployed live with **FastAPI + Docker** and **NO Google login gate** so any interviewer can test it in 10 seconds.

## 2. Production `Dockerfile` Template (FastAPI + uv)
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 3. Launch & Outreach Checklist
- [ ] Deploy Capstone live and verify public URL works without login.
- [ ] Put Eval Scoreboard + Architecture diagram at the top of `README.md`.
- [ ] Post a 60-second working demo video on LinkedIn & X.
- [ ] Apply directly to funded startups & product engineering teams.
