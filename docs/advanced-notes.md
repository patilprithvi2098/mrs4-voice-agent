# Advanced notes: read one call like an FDE / AI PM

Use our own data. Source: web call `6666641b` (16 Dec, noisy class), from `python3 agent.py latency <id>`.

## 1. Where the time goes in one turn
Reply delay = endpointing + STT final + LLM + TTS first audio + network.

| Hop | Our median | Worst | What drives it | Lever (and its cost) |
|-----|-----------|-------|----------------|----------------------|
| Endpointing (caller stops → STT final) | 653 ms | 4,025 ms | Silence threshold; **noise** makes the caller "keep talking" | Lower endpointing = faster but cuts slow speakers; noise filter |
| LLM (start → done) | ~720 ms | 948 ms | Model size, prompt length (4 k chars), 6 tool schemas, history grows each turn | Shorter prompt, faster model (Gemini Flash / Groq), prompt caching |
| TTS start → agent speaks | 101 ms | 101 ms | Streaming TTS | Already good |
| **Total** | **1,496 ms** | **4,767 ms** | | Bolna target < 600 ms is for a lean agent; ours is a tool agent |

The LLM is our steady cost. The worst case came from noise, not the model. In a defence, say both numbers and name the biggest hop.

## 2. Why the noisy call broke (barge-in mechanics)
VAD (voice activity detection) cannot tell the caller from the instructor. The STT wrote his lecture as caller speech, so:
- barge-in fired (`interrupted: true` on 5 user turns), and the agent stopped mid-sentence ("Please provide your full…");
- endpointing never saw silence, so one turn waited 4 s;
- the LLM got junk ("ten gig", "one zero zero…" instead of "nine zero…"), so no tool ran.
Controls: noise suppression (steady noise) ≠ background-voice cancellation (other humans). Raise words-before-interrupt (we went 2 → 3). Headset mic. Test with real noise, not only a quiet room.

## 3. Cost per call, from the real record
51 s web call = 9.44 US cents → about $0.11 per minute (header estimate $0.093/min; the gap is pulse rounding and LLM tokens).
Per call ≈ $0.11 × 2.5 min ≈ $0.28 ≈ ₹23. If 80 % resolve → ₹29 per resolved call. Compare to a human front-desk call (≈ ₹45, deck example).
The LLM cost grows every turn because the whole prompt + history is resent. Shorter calls and shorter prompts cut cost and latency together.

## 4. Hallucination controls we actually use
- Grounding: "use only facts from tool results"; tested by asking for 20 Dec (no slots) and parking (no data).
- Read-back + clear yes before writes; "maybe" test.
- Ownership rule on writes: cancel only IDs the lookup returned (test 17).
- Low temperature (0.2) so the same input gives the same words.

## 5. Evals: two batches (mentor's advice)
1. **Logic batch (text, cheap, many):** flows, errors, injection, ownership, "maybe", off-topic, emergency. Run in Chat after every prompt change (a regression suite).
2. **Voice batch (manual, few):** numbers spoken with pauses, names, interruption, language switch, slow tool and dead air, noise.
Report a pass rate per batch and the fails with their fix.

## 6. What changes at 10,000 calls a day
Concurrency tier (we have max 2), a second STT and TTS vendor as fallback, Indian-region routing for data residency, an LLM judge on transcripts with 10 % human review, alerts on p95 latency and tool error rate, and moving off a per-minute platform fee to a framework (Pipecat/LiveKit) when volume justifies engineers.
