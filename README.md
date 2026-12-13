# EnglishRally AI — Listen. Speak. Learn. Succeed.
**Developed by Dr Sisay Debele.** Version 1.0.0 personal learning pilot, 13 December 2026.

## What is included
20 original introductory adult lessons (Pre-A1–B2), 80 vocabulary entries, 80 objective practice items, a 15-question sample check, 331 synthetic UK English MP3 clips, speaking/dictation, temporary recording playback, reading, writing, listening, grammar, role-play, local profiles, revision, progress export and a PWA. No registration or daily lesson quota. The local AI teacher is a turn-based Ollama integration, not a real-time audio model; it is optional. Free correction uses explicit limited rules. No automated pronunciation scores, full CEFR curriculum, accredited assessments, or verified educational efficacy are claimed. See docs/ACCEPTANCE.md and docs/TRACEABILITY.csv.

## Publish the free website to GitHub Pages
Create a **new** public repository `EnglishRally-AI` under your account, do not initialise with a README. Do not replace LearnRally. Extract this archive into `D:\EnglishRally\EnglishRally_AI`. Check the contents include `.github`, `audio`, `backend`, `tests`, `index.html`. Do not upload the ZIP itself. Use PowerShell, not the browser file selector (331 audio files exceed the web upload limit).

```powershell
cd D:\EnglishRally\EnglishRally_AI
git init -b main
git add --all
git commit -m "EnglishRally personal learning pilot"
git remote add origin https://github.com/eshdeb/EnglishRally-AI.git
git push -u origin main
```
Confirm the remote is YOUR new repository before running. If the directory already contains `.git`, do not initialise or change remotes blindly. GitHub may request sign-in. The included CI runs Chromium, Firefox and WebKit on Ubuntu 24.04. Check Actions and resolve failures. For personal pilot deployment, select Settings > Pages > Build and deployment > Deploy from a branch > main / (root) > Save. Check Pages deployment status and test the website before sharing. Proposed URL (not yet published or verified): `https://eshdeb.github.io/EnglishRally-AI/`. Generate the QR from that verified URL only. Use normal Safari on iPad and Add to Home Screen if available. Do not delete website data to update.

## Run optional genuine local AI without paid API quotas
GitHub Pages cannot run the model. Use a personal Windows computer, with permission to install software; keep the server bound to loopback. Install Python 3 and Ollama from their official sites. Download a local model (size, RAM, response speed depend on device; the 3B example is a starting point, not an accuracy guarantee):

```powershell
ollama pull qwen2.5:3b
cd D:\EnglishRally\EnglishRally_AI
$env:ER_MODEL = "qwen2.5:3b"
python backend/server.py
```
Open `http://127.0.0.1:8765/` in Chrome/Edge and select AI teacher. If Ollama is not running, start it via its app or `ollama serve`. Configure Ollama for local-only use and choose a downloaded model, not a cloud model. Speak using browser dictation, correct the transcript, Send to AI teacher and listen. Dynamic voice depends on the device; click Read response aloud if autoplay is restricted. There is no daily AI allowance or paid provider call in this edition; local computer resources, model context, maximum response length and a single concurrent request are practical limits. Browser dictation may transmit audio to the browser provider and is not guaranteed offline. The local AI edition is **not** remotely available on an iPad/phone, and its learning data is separate from the GitHub Pages origin; move profiles by backup export/import if needed. Do not expose the local server or Ollama to the internet. A secured, authenticated HTTPS backend would be a separate deployment for remote AI access.

## Checks
`python tests/static_check.py` requires Node. `python tests/browser.py` requires Playwright and installed browser binaries. The hosted test was blocked in the authoring environment; CI is supplied but has not run. See docs/ACCEPTANCE.md. For content regeneration, `python tools/generate_content.py` requires eSpeak and FFmpeg; update the SW inventory and version if content changes. Original written content and synthetic clips require independent review before commercial or general public release.
