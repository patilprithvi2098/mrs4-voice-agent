# Deck: {{CLIENT}} voice agent (read without a presenter; one idea per slide)
Turn into slides on the day (pptx skill or Google Slides). Fill every {{…}} with measured numbers.

1. **Title** — "{{CLIENT}}: {{the job}} answered by a voice agent, 24×7, in English{{ and LANGUAGES}}." Agent ID and web-call link.
2. **The problem** — today: {{calls/month}}, {{wait time}}, {{cost of a human call ₹}}; what callers want ({{top 2 intents}}).
3. **What the agent does** — one real transcript excerpt: identity verified → task → read-back → yes → done → {{notify}} message arrives.
4. **How it works** — components map (from README) in one picture; tools with filler and failure lines.
5. **Safe by design** — hallucination controls: facts only from tools, writes need read-back + clear yes, ownership rule, no retry on writes, injection refused, emergency → 112 + human, transfer when blocked.
6. **It holds up under attack** — test table: {{PASS}}/{{RUN}} incl. 401/404/409/422/500, slow tool, injection, "maybe", cross-customer ID, emergency, language switch. One "failed → root cause → fixed" example.
7. **Speed** — reply delay median {{MEDIAN}} ms, worst {{WORST}} ms; biggest hop {{hop}}; filler covers tool waits; what we would do next ({{lever}}).
8. **Cost vs a human** — ₹ {{per min}} × {{min}} = ₹ {{per call}}; human ≈ ₹ {{…}}; saving {{%}} at {{resolution rate}}. Volume deals lower the per-minute price; Cartesia cheaper than ElevenLabs for Indian languages.
9. **How we keep it good** — evals: a low-context "normal caller" simulator runs scenarios; a separate LLM judge scores transcripts; 10 % human review.
10. **Limits and next steps** — honest limits; pilot plan: {{weeks}}, go if {{metric ≥ target}}; at 10,000 calls/day: concurrency, second vendor, Indian-region routing.
