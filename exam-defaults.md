# Exam defaults (decided before the day, so the skill does not ask)

Edit these now. On the day the `voice-exam-build` skill reads this file and asks only about gaps in the brief.

| Decision | Default | Why |
|----------|---------|-----|
| Problem | Hard problem only. Never switch to medium mid-exam. | Nobody knows their score during the exam, so "medium if hard < 50 %" cannot be acted on. |
| Domain D (bank) | Hard = the 45-min no-code defence: use `docs/D-bank-defence.md`. Build only if the brief also asks for an agent. | The defence is talking, not building. |
| Languages | English + Hindi. **If the assigned problem needs another language (insurance hard does), ask the user which one before building.** | Decided by the user 21 Dec. Kannada is ready to copy from `agents/carefirst/`; any other language needs a voice, translations and tests. |
| Agent persona | Female, first name that suits the brand (e.g. Priya), says "I am an AI assistant" in the welcome. | Honest disclosure; matches the tested voices. |
| English voice | ElevenLabs eleven_v4_turbo, Angelica `IkSv4tkouLJ6kYsQA7XD` | Tested 16 Dec. |
| Kannada (only if picked as the third language) | STT Sarvam saaras:v4 `kn` · voice Cartesia sonic-3.6 Kavita `56e35e2d-6eb6-4226-ab8b-9776515a7094` | Tested in Chat 16 Dec. |
| Hindi | STT Sarvam saaras:v4 `hi` · voice Cartesia sonic-3.6 Arushi `95d51f79-c397-46f9-b49a-23763d3eaa2d` | Tested in Chat 16 Dec. |
| LLM | gpt-4.1-mini, temperature 0.2, max_tokens 150 | Reliable tool calls; retires 31 Dec, fine for 23 Dec. |
| Transfer number | `TRANSFER_NUMBER` in `.env` | Rings my phone. |
| Notify | Telegram if `/start <student_code>` was sent to the class bot beforehand, else email via the sandbox. If neither endpoint exists on the day: say so in the README and the note, and show the Transfer Call rule instead. | Endpoint not in the spec yet. |
| Wallet | Top up before the day. Keep at least **$2 untouched** after 13:00 for the grader's calls. | Grader calls through our key after 14:00. |
| Freeze | No changes to the agent after 13:00. Submit the last known-good version. | A late fix that breaks the agent is worse than a known small bug. |
| Agents on the key | Submit one agent ID. Delete or rename the rehearsal agents (CareFirst) before 13:30. | The grader calls through our key. |
| Exam-day account access | Clone the repo, copy `.env` from my laptop (never via chat or GitHub), log in to Bolna in Chrome myself. | Different Claude account on the day. |
