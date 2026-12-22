# Example: a design defence instead of a build

Some briefs ask you to pitch a rollout rather than build an agent. This example is for a private bank (EMI reminders and card-block calls). The numbers are working assumptions: replace them with your own and check the regulations before you use them.

## The six things the defence must cover 
1. **Client systems map** — core banking (loans, EMI schedule), card management system (block card), CRM, contact centre/dialler, SMS/WhatsApp/Telegram vendor, human queue, audit log. For each: agent reads / agent writes / owner.
2. **Deployment and data residency (India)** — RBI data-localisation: payment data stays in India. Bolna Indian-server routing; LLM on Azure OpenAI India or AWS Bedrock India; transcripts in India region; PII masking in logs ("98XXXXXX10"); retention period; DPDP Act 2023 consent and erasure; self-hosted option for the bank's VPC.
3. **6-week pilot with a go/no-go rule** — wk 1–2 integration + 300 simulated calls; wk 3–4 10 % of EMI reminders, read-only then write; wk 5–6 30 %. Go if: PTP rate ≥ human − 5 pts, complaint rate ≤ human, 0 data leaks, p95 latency < 2 s, card-block success ≥ 99 % with human fallback. Otherwise no-go or extend.
4. **Cost per call vs human** — AI ≈ ₹6/min × 2 min; human ≈ ₹35k/month agent → cost per promise-to-pay.
5. **Top 5 risks** — (a) wrong-person disclosure → DOB check before any data, no loan talk with family; (b) hallucinated amount/waiver → grounding + read-back, no offers outside the tool; (c) RBI fair-practice breach (calls 8 AM–7 PM, no threats, recording consent); (d) card-block failure on a fraud call → instant human transfer, never let the bot be the only path; (e) vendor outage → second STT/TTS, fall back to IVR/human queue.
6. **First-meeting plan** — who's in the room (Head of Collections = buyer; CISO, compliance, IT), 3 discovery numbers (calls/month, cost per human call, current PTP/connect rate), the demo (60 s Hindi EMI call), ask = scoped pilot + test environment for write APIs.

## Optional demo
Reuse `agents/` pattern with the bank endpoints if time allows.
