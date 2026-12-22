# Voice agent builder for Bolna

Paste a brief, and Claude Code builds you a working phone agent on [Bolna](https://bolna.ai): it asks what is missing, builds, tests, listens to your feedback after each call, and fixes. Any business, any language Bolna supports.

## Start (about 5 minutes)
You need [Claude Code](https://claude.com/claude-code), Python 3, and a Bolna account with some credit.

1. Clone this repo and open the folder in Claude Code.
2. `cp .env.example .env`, then fill in your own keys. This file is never uploaded.
3. `python3 agent.py check` to confirm the key works.
4. Paste your brief and type `/voice-agent-build`.

The first run asks which languages you speak, your country, your deadline and where messages should go. Your answers are saved in `my-setup.md`, which stays on your computer.

## What happens
1. **Understand:** Claude says the brief back to you and asks only about gaps, including an extra language if the brief needs one.
2. **Build:** it copies the example agent, changes the tools, script and languages, and puts it live on Bolna.
3. **Test:** it runs up to 19 checks, including wrong identity, system errors, "maybe" instead of yes, and attempts to trick the agent.
4. **Your calls:** you call it, say what sounded wrong, and it fixes that. Repeat until you are happy.
5. **Hand over:** README, one-page note, slide outline and a check of every line of the brief.

You do three things yourself: sign in to Bolna, make the test calls, and approve anything that goes public. Calls and tests use your Bolna credit.

## What is inside
| Path | What it is |
|------|------------|
| `.claude/skills/voice-agent-build/` | The skill and its test list |
| `agent.py` | Create, update, call and measure agents. No installs needed. |
| `agents/carefirst/` | A complete example: a clinic front desk in English, Hindi and Kannada ([details](agents/carefirst/README.md)) |
| `setup.example.md` | The questions the skill asks you |
| `templates/` | Blank README, one-page note, slides and test log |
| `LESSONS.md`, `docs/` | What broke and why; how to read delay and cost; an example design pitch |

## Limits
- The example calls a practice API that needs its own key. For your own agent, use your own API.
- Transfer to a human works only on a real phone call, not in Chat.
- The example has been tested in Chat and on two web calls. Transfer and the Hindi and Kannada voices are not yet proven on a call.
- The example uses gpt-4.1-mini, which Bolna retires on 31 Dec 2026. Pick a current model after that.
- Check the call-recording, consent and data rules for your country before calling real customers.
