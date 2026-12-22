# Setup template

The `voice-agent-build` skill asks you these questions on its first run and writes your answers to `my-setup.md` (git-ignored). To skip the questions, copy this file to `my-setup.md` and fill it in.

| Decision | My answer | Notes |
|----------|-----------|-------|
| Languages I can speak and test | | A language nobody can test by voice is a risk. |
| Country and emergency number | | India 112, UK 999, US 911. |
| Agent persona | | Name, voice gender. It always says it is an AI. |
| Voices | | `python3 agent.py voices <code>` lists them. |
| LLM | gpt-4.1-mini, temperature 0.2, max_tokens 150 | Check Bolna still offers it. |
| Transfer number | `TRANSFER_NUMBER` in `.env` | Never write the number here. |
| Message after the call | | Telegram, email, WhatsApp or none. |
| Bolna balance to keep untouched | | For calls others make after you finish. |
| Deadline and freeze time | | Stop changing the agent about an hour before the deadline. |

## Extra rules from my brief, course or company

(paste here)
