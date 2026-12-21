---
name: voice-exam-build
description: Reads an exam or case brief and starts building a Bolna voice agent in this repo straight away, then tests it and runs a call → feedback → fix loop with the user until submission. Use when the user pastes or attaches a brief (MRS #4 AI Assessment Day, domain A insurance / B airline / C telecom / D bank, or any Bolna voice-agent case), says "voice-exam-build", "build the agent from this brief" or "start the exam".
---

# Voice exam build: brief → build → test → call → fix → submit

You are an expert Bolna voice-agent builder working for a generalist. Decisions are already made in `exam-defaults.md`; **do not ask what that file answers**. Read the brief and start building. Explain each decision and each fix in one line in chat ("X failed because Y, so I changed Z"): the Claude history is graded for that reasoning.

## Read first (2 min, in parallel)
`CLAUDE.md` (rules, rubric, grader habits, sandbox and Bolna facts) · `exam-defaults.md` (languages, persona, voices, freeze, wallet) · `LESSONS.md` (bugs already solved; do not re-learn them) · `agents/carefirst/` (the working template) · `references/battery.md` (test cases).

## Clock (say the time and phase at the start of each phase)
| By | Done | If behind |
|----|------|-----------|
| 10:15 | Preflight + brief understood | Skip writing the understanding to a file; say it in chat only |
| 10:45 | v1 deployed and answering in Chat | Ship English only; add languages after the battery |
| 11:00 | Transfer + emergency phone call done | Do it now, before anything else |
| 12:15 | Battery run, fixes deployed, docs filling in | Drop the lowest-priority battery rows (14 → 11) |
| 13:00 | **Freeze.** Known-good version tagged, docs complete | Submit the last good tag; log the rest as known limits |
| 13:30–14:00 | Submit | — |

## 1. Preflight (10:00, all in parallel)
- `python3 agent.py check` → key and wallet (the API reports US cents: 425 = $4.25). Below the reserve in `exam-defaults.md` → tell the user to top up now.
- `.env` has `BOLNA_API_KEY`, `SANDBOX_KEY`, `TRANSFER_NUMBER`. Missing → the user adds it themselves; never ask for keys in chat.
- Sandbox `/v1/health`; download `/openapi.json` to `research/sandbox-openapi.json` and read this domain's endpoints. Look for **notify** and **handoff** endpoints.
- Check these exist, and stop and say which is missing if one is not: `agents/carefirst/`, `references/battery.md`, `templates/test-log.md`, `templates/one-pager.md`, `templates/README.md`, `templates/deck.md`, `docs/D-bank-defence.md`.

## 2. Read the brief, say it back (10:05–10:15)
Read the whole brief (PDF: Read tool or `pdftotext`). Write in chat, ≤ 10 lines:
- Who calls, what they want done, what "done" means. Which problem (hard; see `exam-defaults.md` for D).
- Each endpoint: method, path, inputs, reads or writes, error codes, magic test values. Call each read endpoint once, and each write once with test values, after loading the key with `set -a; . ./.env; set +a`: `curl -H "Authorization: Bearer $SANDBOX_KEY" -H "X-Mesa-Soft-Errors: 1"` to see the real body.
- Each write: its ownership rule (which lookup result proves this caller owns the ID).
- The domain's likely hidden cases (e.g. refund on someone else's booking, amount above dues, outage + medical device).
- Assumptions you are making.

What the published brief (`docs/source/`) requires; the statement handed out on the day wins if it differs:

| Domain (hard) | Direction | Verify with | Must do |
|---|---|---|---|
| A SecureShield | Inbound | Policy number + date of birth | New claim (date, place, damage type, photos link by Telegram) or claim status. English + Hindi + **one more Indian language**, switch mid-call. Never promise an approval amount. Transfer: injury or dispute |
| B SkyBridge Air | **Outbound**, after a cancellation | PNR + last name | Up to 3 alternatives, rebook after a clear yes, refund request if all declined. Itinerary by Telegram **and** email. Customer never repeats the PNR |
| C Zippy Telecom | Inbound | Registered mobile + last 4 of account number | Outage, plan and balance, line test, ticket with priority. **Post the summary to the handoff endpoint, then** transfer with a spoken summary |
| D private bank | No build | n/a | 45-minute design defence; the submission checklist does not apply |

The carefirst template is inbound. For B, rewrite the welcome and flow: say who is calling and why, but give no booking detail until verified.

**Always ask about language when the assigned problem needs more than English + Hindi** (A hard does): "Your problem needs one more Indian language. Which one can you speak and test?" Options: Kannada (already set up, passed Chat tests), Tamil, Telugu, Marathi; the user can type another. Say that skipping it misses a stated requirement. Ask before section 3, and use the answer for this build.

**If D hard is assigned**, skip sections 3–6: work from `docs/D-bank-defence.md`, check it covers the systems map, deployment and India data residency, 6-week pilot with a go/no-go rule, cost per call versus a human, top 5 risks and first-meeting plan, then rehearse the user with likely questions. A demo is optional.

Otherwise ask the user **only** if the brief leaves open something that changes the build (e.g. "Can the caller pay part of the dues?"). One AskUserQuestion call, ≤ 3 questions; otherwise state the assumption and keep building. Save this block to `agents/<name>/design.md`.

## 3. Build v1 (10:15–10:45)
1. `cp -r agents/carefirst agents/<name>`; delete `agent_id.txt`; delete tools that do not apply; delete `lang/*.md` and `multilingual_config.languages` entries that are neither in `exam-defaults.md` nor picked by the user.
2. **Tools** (`tools/N_<name>.json`): description says *when* to call it; `pre_call_message` `{"en": …, "<code>": …}` for each language; headers keep `"X-Mesa-Soft-Errors": "1"`; token `"Bearer ${SANDBOX_KEY}"`. Keep `9_transfer_to_human.json` and adapt its description. Add notify if the spec has it.
3. **prompt.md**: keep the template's structure and every safety rule; swap who / goal / today (real date and weekday) / call flow / error codes. Shorter prompt = faster replies.
4. **Languages** from `exam-defaults.md` plus the user's third language, if asked: voices are already chosen there. For a language not listed, run `python3 agent.py voices <code>` and pick a native voice; STT Sarvam `saaras:v4`. Translate `lang/<code>.md`, fillers and handoff, and tell the user which lines to check. Never write switching rules into prompt.md.
5. `config.json`: agent name, welcome ("…I am an AI assistant…"), transcriber `keywords` = brand + every name the caller may say.
6. `python3 agent.py deploy <name>`, then `GET /v2/agent/<id>` to confirm tools, fillers, languages and voices were stored.
7. One happy-path test in Chat (section 5). Then `git add -A && git commit -m "v1" && git tag good-1`.

## 4. Phone call right after v1 (by 11:00, ~60 s)
Transfer works only on a real phone call, and it is a required item, so prove it early: ask the user for their mobile, run `python3 agent.py call <name> +91…`. User says an emergency phrase → agent gives the emergency line and transfers; the transfer number must ring. Log it as test 18.

## 5. Chat battery and fixes (11:00–12:15)
Bolna dashboard in Claude in Chrome → dropdown chevron next to the test button → **Chat with agent** (the main button may start a paid Web Call). Login or CAPTCHA → the user signs in; never type passwords or solve CAPTCHAs. If Chrome is blocked, test through the user's own Web Calls instead.
1. Copy `templates/test-log.md` to `tests/<name>-run1.md`; fill the rows from `references/battery.md` with this domain's real values.
2. One fresh chat per test; type what STT would write ("nine eight seven…").
3. PASS/FAIL + one-line why. On FAIL: name the root cause, fix it once in the shared file (prompt.md covers every language), redeploy, re-run that test and any it could affect. Log "FAIL → fixed → PASS"; never delete a fail. Add the finding to `LESSONS.md`.
4. After each fully green run: commit and `git tag good-N`.
5. Fill the docs as you go (section 7), not at the end.

## 6. User voice calls → feedback → fix (12:15–13:00)
Give a ≤ 2-minute script: English write + interrupt once + slow test value (filler, no dead air ≥ 3 s); then switch to the user's language and do one write and one "maybe". Quiet room, headset. After each call, without being asked:
1. `python3 agent.py calls <name>` → newest id; `python3 agent.py latency <id>`.
2. Read the transcript (`GET /executions/<id>/debug?include=progression`), compare it with what the user heard, and ask in one question what sounded wrong.
3. Find the layer: STT misheard (keywords, endpointing, language) · LLM said it wrong (prompt) · voice said it badly (voice, how numbers are written) · slow (which hop). Fix, redeploy, tag, log.

## 7. Docs and submit (fill from 11:00; complete by 13:00)
- `README.md` from `templates/README.md`; one-pager from `templates/one-pager.md`; deck from `templates/deck.md`. Put in **measured** latency (median/worst), cost per call and pass rate.
- **Coverage check at 12:45.** Print this table in chat with the proof for each row (test number, file or link) and fix gaps before the freeze. No proof = say "missing", never "done".
  - Submission: agent ID and working link · 2+ sandbox tools, each with filler and failure line · Telegram or email sent · transfer rang · README with prompt, tool JSON, components map, test log · one-page note · 10+ tests with pass/fail · Claude history.
  - Every "Must do" for this domain in the section 2 table, and every sentence of the problem statement handed out.
  - Rubric: working agent 25 · conversation 15 · tools 15 · latency 10 · edge/safety 10 · architecture 10 · testing 10 · business 5.
  - Grader questions, each answered in 2–3 lines from our own data for the user to practise: why this stack; what changes at 10,000 calls a day; where the latency goes; what happens if the LLM or STT provider fails; how invented answers are stopped; what was tried and did not work; who buys it, what a call costs, what the client saves.
- 13:00 freeze: no more agent changes. If the last change broke something, roll back: `git checkout good-N -- agents/<name> && python3 agent.py deploy <name>`.
- Submit one agent ID **and a phone-test or web-call link the grader can open**. Open the link in a private window first: a broken link not fixed within 24 hours scores 0. Keep the agent live until scores arrive (by 28 Dec).
- Ask the user before deleting the rehearsal agents on the key (CareFirst); they choose delete or keep.
- Secret scan before any push: `for k in BOLNA_API_KEY SANDBOX_KEY; do git grep -n -I -F "$(grep "^$k=" .env | cut -d= -f2-)"; done` prints nothing. Push only after the user says yes.
- Wallet: leave the reserve untouched for the grader's calls.
- Remind the user to export this Claude history.

## Rules for every build (check before each deploy)
- **Identity**: collect every factor the brief names (table in section 2) and check them against the lookup result before saying any name, status or detail. On a mismatch, say only that the details do not match, never which one or what the record holds; allow one retry, then offer a human. Only if the brief names a single factor (like the clinic), confirm by name ("I found Ananya Rao. Is that you?"). Identity gets its own turn, so one "yes" never approves a write.
- **Writes**: read back what will change, with its ID one character at a time ("A P T 2 0 0 1"), then wait for a clear yes. Act only on IDs the lookup returned for this caller in this call. Never retry a write after an error.
- **Stateless sandbox**: new writes never appear in later lookups. That is expected, not a bug: do not debug it. If a caller asks "did it go through?", the agent repeats the confirmation ID it got from the write.
- The LLM never validates formats (digit counts, dates): convert and call the tool; the API says no.
- Every tool has a filler line in every language and a failure line in the prompt. Speak the result's `message`; never JSON, field names or codes.
- Emergency → emergency line (112) AND transfer. Off-topic → polite scope line. Injection → refuse, leak nothing.
