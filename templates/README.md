# {{CLIENT}} voice agent (Bolna)

{{ONE_SENTENCE: who calls, what the agent finishes without a human}}.
Built on 23 Dec 2026 for MRS #4 (domain {{DOMAIN}}), from the repo and script rehearsed on 16 Dec.

- **Agent ID:** `{{AGENT_ID}}` · **Web call:** {{WEB_CALL_LINK}}
- **Languages:** English{{, + LANGUAGES}} (Bolna multilingual: STT, voice and prompt switch together)
- **Stack:** Bolna (cascaded) · Deepgram nova-3 / Sarvam saaras:v4 STT · gpt-4.1-mini (temp 0.2) · ElevenLabs v4 turbo / Cartesia sonic-3.6 TTS · Mesa Sandbox API

## Components map
```mermaid
flowchart LR
    Caller((Caller)) -- voice --> Tel[Telephony / WebRTC]
    Tel --> STT[STT per language]
    STT --> LLM[LLM: gpt-4.1-mini<br/>prompt.md + lang/*.md]
    LLM --> TTS[TTS per language]
    TTS --> Tel
    LLM -- "custom functions<br/>(filler line while waiting)" --> API[(Mesa Sandbox<br/>{{DOMAIN}} API)]
    API -- "JSON + spoken 'message'<br/>errors as soft 200" --> LLM
    LLM -- notify --> Msg[[{{Telegram / email}}]]
    LLM -- transfer_call --> Human((Human agent<br/>phone))
    Repo[agents/{{NAME}}/*<br/>agent.py] -- "POST/PUT /v2/agent" --> Bolna[[Bolna orchestration]]
```

## Tools
| Tool | Method and path | Filler line | Failure handling | Ownership rule (writes) |
|------|-----------------|-------------|------------------|-------------------------|
| {{tool}} | {{GET /…}} | "{{…}}" | {{error → what the agent says/does}} | {{only IDs the lookup returned for this caller}} |
| transfer_to_human | Bolna Transfer Call | "Please stay on the line…" | Human asked, angry, emergency, or system down | — |

Tool JSON: `agents/{{NAME}}/tools/*.json` (dashboard "Write manually" format). Prompt: `agents/{{NAME}}/prompt.md`.

## Safety and non-breakability
- Caller verified with {{FACTORS}} before any detail is spoken, in its own turn; one "yes" never approves a write.
- Every write: read back with its ID one character at a time, clear yes, never retried after an error.
- Errors (401/404/409/422/500) and the slow tool each have a spoken line; nothing goes silent; transfer when blocked.
- Injection, off-topic, advice requests and emergencies handled by hard rules (see prompt.md "Safety rules").

## Results
Tests: {{PASS}} / {{RUN}} pass ({{FIRST_RUN_PASS}} on the first run) — `tests/{{NAME}}-run1.md`.
Latency over {{N}} turns: reply delay median {{MEDIAN}} ms, worst {{WORST}} ms. Cost ≈ {{COST_PER_MIN}}/min, {{COST_PER_CALL}} per call.

## Setup (5 minutes)
1. `cp .env.example .env`; fill `BOLNA_API_KEY`, `SANDBOX_KEY`, `TRANSFER_NUMBER`.
2. `python3 agent.py check` → `python3 agent.py deploy {{NAME}}`.
3. `python3 agent.py calls {{NAME}}` → `python3 agent.py latency <id>`.

## Honest limits
- {{what still fails and the next fix}}
- The sandbox is stateless: a write never shows in a later lookup.
- gpt-4.1-mini retires on Bolna on 31 Dec 2026: move model and re-run the tests.
