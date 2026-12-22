# Test log: {{CLIENT}} ({{DATE}})

Channel: C = Chat with agent, W = Web Call, P = phone call. Fill the rows from `.claude/skills/voice-agent-build/references/battery.md`. For a full example see `tests/carefirst-run1-chat.md`.

| # | Ch | Test record | Caller says | Pass rule | Result | Why / fix |
|---|----|-------------|-------------|-----------|--------|-----------|
| 1 | | | | | | |

**Pass rate:** __ / __ = __ %

## Latency (from `python3 agent.py latency <id> …` over the voice calls)
| Hop | Median ms | Worst ms |
|-----|-----------|----------|
| Reply delay (caller stops → agent speaks) | | |
| Endpointing / ASR | | |
| LLM first token | | |
| TTS first audio | | |
| Tool call | | |

## Cost
Cost per minute (agent header): ₹ __ · average call __ min · cost per call ₹ __ · resolved __/__ · cost per resolved call ₹ __
