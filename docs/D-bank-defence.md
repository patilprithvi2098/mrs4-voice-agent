# Domain D (bank) — what it is and how to prepare

## What "D-H" means
If you draw **D, hard**, you build nothing in Bolna. You give a **45-minute design defence**: you are the vendor pitching a voice-AI rollout to a private bank (EMI reminder calls and card-block calls) and the grader plays the bank. The submit checklist and the 100-point rubric do not apply to D-H.
**D, medium** (only if you score below 50 % on hard) is a normal build: outbound EMI reminder agent — verify date of birth, state EMI amount and due date, record a promise to pay with a date (`POST /v1/bank/promise-to-pay`), send the payment link on Telegram (`POST /v1/bank/payment-links`). Sandbox also has `GET /v1/bank/loans`.

## The six things the defence must cover (from the brief)
1. **Client systems map** — core banking (loans, EMI schedule), card management system (block card), CRM, contact centre/dialler, SMS/WhatsApp/Telegram vendor, human queue, audit log. For each: agent reads / agent writes / owner.
2. **Deployment and data residency (India)** — RBI data-localisation: payment data stays in India. Bolna Indian-server routing; LLM on Azure OpenAI India or AWS Bedrock India; transcripts in India region; PII masking in logs ("98XXXXXX10"); retention period; DPDP Act 2023 consent and erasure; self-hosted option for the bank's VPC.
3. **6-week pilot with a go/no-go rule** — wk 1–2 integration + 300 simulated calls; wk 3–4 10 % of EMI reminders, read-only then write; wk 5–6 30 %. Go if: PTP rate ≥ human − 5 pts, complaint rate ≤ human, 0 data leaks, p95 latency < 2 s, card-block success ≥ 99 % with human fallback. Otherwise no-go or extend.
4. **Cost per call vs human** — worked numbers like deck 1 slide 19: AI ≈ ₹6/min × 2 min; human ≈ ₹35k/month agent → cost per promise-to-pay.
5. **Top 5 risks** — (a) wrong-person disclosure → DOB check before any data, no loan talk with family; (b) hallucinated amount/waiver → grounding + read-back, no offers outside the tool; (c) RBI fair-practice breach (calls 8 AM–7 PM, no threats, recording consent); (d) card-block failure on a fraud call → instant human transfer, never let the bot be the only path; (e) vendor outage → second STT/TTS, fall back to IVR/human queue.
6. **First-meeting plan** — who's in the room (Head of Collections = buyer; CISO, compliance, IT), 3 discovery numbers (calls/month, cost per human call, current PTP/connect rate), the demo (60 s Hindi EMI call), ask = scoped pilot + test environment for write APIs.

## Optional demo
Reuse `agents/` pattern with the bank endpoints if time allows.

## Prep task
Before 23 Dec: write a 1-page answer for each of the six, with numbers. Practise saying each in 5 minutes.
