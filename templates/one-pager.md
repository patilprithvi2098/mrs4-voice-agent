# <Client> voice agent — one-page note

**What it does:** <one sentence: who calls, what the agent finishes without a human>.
**Agent:** ID `<agent_id>` · web call `<link>` · repo `<link>`

## Stack and why
| Layer | Choice | Why | Fallback |
|-------|--------|-----|----------|
| Telephony | Plivo (Bolna) | Indian presence, low round-trip | Exotel |
| STT | Deepgram nova-3, endpointing 300 ms | lowest latency, keyword boost for names | Sarvam saaras for Hindi/Kannada |
| LLM | gpt-4.1-mini, temp 0.2, 150 tokens | fast TTFT, reliable tool calls, same words every call | Gemini 2.5 Flash |
| TTS | ElevenLabs v4 turbo | natural English, streaming | Sarvam bulbul for Indian languages |
| Orchestration | Bolna, agent built from `agent.py` | pilot in hours, versioned config | Pipecat at 10k calls/day |

## Latency (n = __ turns over __ calls)
Reply delay median __ ms, worst __ ms. Biggest hop: __. Tool call median __ ms, worst __ ms (filler line covers it).
One change I made: <e.g. endpointing 250 → 300 ms: fewer cut-offs while callers read numbers>.

## Cost per call
₹ __/min × __ min = ₹ __ per call. Resolved __ % → ₹ __ per resolved call. Human call ≈ ₹ __ → saving __ %.

## Business case
Buyer: <title>. Volume: <calls/month>. Pilot: <weeks>, go if <metric ≥ target>, no-go if <…>.
Price: <model, e.g. ₹ __ per resolved call>. What the client saves per month: ₹ __.

## Honest limits
- <what still fails and the next fix>
- Book/cancel are not idempotent: we never retry a write.
- gpt-4.1-mini retires 31 Dec 2026 on Bolna: move to Gemma 4 / Gemini Flash and re-run the test set.

## At 10,000 calls a day
Concurrency tier, second STT/TTS vendor, Indian-region routing, prompt caching, LLM judge on transcripts with 10 % human review.
