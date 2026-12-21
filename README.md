# CareFirst Clinic voice agent (Bolna)

An inbound voice agent for a clinic front desk. It finds the patient by mobile number, offers only real free slots, books or cancels after a clear "yes", handles API errors without going silent, sends emergencies to 112 and transfers to a human on request.
Practice build for MRS #4 (16 Dec 2026). The same repo and script are reused for the exam domain on 23 Dec.

- **Agent ID:** `f3077eef-974c-464e-95c2-811eac6d3a42`
- **Stack:** Bolna (cascaded) · Deepgram nova-3 STT · gpt-4.1-mini (temperature 0.2) · ElevenLabs v4 turbo TTS · Mesa Sandbox API

## Components map

```mermaid
flowchart LR
    Caller((Patient)) -- voice --> Tel[Telephony / WebRTC]
    Tel --> STT[STT: Deepgram nova-3<br/>endpointing 500 ms]
    STT --> LLM[LLM: gpt-4.1-mini<br/>prompt.md + guardrails]
    LLM --> TTS[TTS: ElevenLabs v4 turbo]
    TTS --> Tel
    LLM -- "custom functions<br/>(filler line while waiting)" --> API[(Mesa Sandbox<br/>clinic API)]
    API -- "JSON + spoken 'message'<br/>errors as soft 200" --> LLM
    LLM -- transfer_call --> Human((Clinic staff<br/>phone))
    Repo[agents/carefirst/*<br/>agent.py] -- "POST/PUT /v2/agent" --> Bolna[[Bolna orchestration]]
    Bolna -.runs.- STT & LLM & TTS
```

| Tool | Method and path | Filler line | Failure handling |
|------|-----------------|-------------|------------------|
| get_patient | GET /clinic/patients | "One moment while I find your record." | NOT_FOUND: ask once more, then call back |
| list_doctors | GET /clinic/doctors | "Let me check our doctors." | UPSTREAM_ERROR: one retry, then colleague |
| get_slots | GET /clinic/slots | "Let me check the free times for you." | Offers only returned times |
| book_appointment | POST /clinic/appointments | "I am booking that for you now." | Clear yes first; never retried; SLOT_NOT_AVAILABLE → offer `available` |
| cancel_appointment | POST /clinic/appointments/cancel | "I am cancelling that appointment now." | Clear yes first; only IDs get_patient returned; never retried |
| transfer_to_human | Bolna Transfer Call | "Please stay on the line…" | Human asked, angry, or system down |

## Setup (5 minutes)
1. `cp .env.example .env` and fill `BOLNA_API_KEY` (Bolna → Developers → API keys), `SANDBOX_KEY`, `TRANSFER_NUMBER`.
2. `python3 agent.py check` — key works, shows wallet.
3. `python3 agent.py deploy carefirst` — creates the agent (or updates it).
4. Test in Bolna → agent → Chat with agent / Web Call.
5. `python3 agent.py calls carefirst` then `python3 agent.py latency <id>` — per-hop latency.

No dependencies: Python 3 standard library only. Secrets stay in `.env` (git-ignored); files use `${NAME}` placeholders.

## Files
- `agents/carefirst/prompt.md` — the system prompt (role, flow, tool rules, error codes, safety).
- `agents/carefirst/tools/*.json` — one file per tool, in the dashboard's "Write manually" format.
- `agents/carefirst/config.json` — models, voice, transcriber, call settings.
- `tests/carefirst-run1-chat.md` — test log with pass/fail and fixes.
- `LESSONS.md` — what broke and why. `docs/advanced-notes.md` — latency, cost, evals explained with our data.

## Results so far
Chat (logic batch): 15 scenarios, 12 PASS first run, 14 after fixes. Voice: 2 web calls; reply delay median 1.5–2.6 s, worst 4.2–4.8 s (LLM ~0.8 s steady; worst cases from noise and mid-number pauses). Cost ≈ $0.11/min.

## Honest limits
- Transfer Call and the slow-tool filler are not yet verified on a voice call.
- Hindi and Kannada are set up with their own STT and voices, but tested only in Chat, not yet on a voice call.
- gpt-4.1-mini retires on Bolna on 31 Dec 2026.
- Book/cancel are not idempotent, so the agent never retries a write.
