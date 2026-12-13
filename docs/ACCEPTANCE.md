# Acceptance record — 13 December 2026
**Designation: personal learning pilot, GitHub-ready source; not fully validated, not deployed.**

Executed: Node syntax check of all three scripts; 20 unique lesson records, 60 reading/listening/grammar question structures with distinct options, 80 vocabulary entries, 331 existing nonempty MP3 files; backend Python compilation. Chromium DOM-injection smoke test with substitute storage: navigation, one quiz attempt, explicit rule correction, all-skipped assessment and settings. HTTP Playwright attempted but navigation blocked by authoring browser policy (ERR_BLOCKED_BY_ADMINISTRATOR); no actual hosted browser test, offline playback, real profile persistence or install test claimed. No local Ollama model was configured or exercised. GitHub Actions provided, not executed; production URL not verified. The actual voice quality, translations and instructional appropriateness are not independently validated.

## Before wider release
- [ ] Run GitHub Actions across Chromium, Firefox and WebKit; investigate failures, do not bypass checks.
- [ ] Test first load, all 331 audio assets, online/offline and PWA install on real iPhone/iPad, Android and desktop. Test updates with existing profiles and backup/restore.
- [ ] Test actual microphone, recording playback and device voice; confirm browser-provider data disclosures.
- [ ] Start local Ollama and run genuine multi-turn conversations with corrected transcripts, check reliability and Amharic explanations. No cloud credentials needed. No detailed phoneme scores.
- [ ] Independent ESOL expert review of all lessons, answer keys and synthetic pronunciations; assess accent inclusivity and accessibility. WCAG audit, privacy/security review and licensing review outstanding.
- [ ] Verify public URL and create QR after successful deployment. Verify QR opens intended version.
- [ ] Complete the master-spec gaps in TRACEABILITY.csv before claiming full V1.0 validated coverage. Real-time speech-to-speech, secure remote AI, specialist pronunciation assessment, full CEFR coverage and commercial functionality not included.

No per-day quota for free content or local model conversation, but finite hardware/context/output limits and browser limitations remain. The local server is intended only for one computer, not public hosting. No paid provider is configured. This is a deliberate scope decision to meet the no paid API requirement, not an implementation of every one of the 37 sections.
