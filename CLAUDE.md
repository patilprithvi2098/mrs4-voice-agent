# Read this first

This repo builds Bolna voice agents from a brief. To start, paste the brief and run the `voice-agent-build` skill (`.claude/skills/voice-agent-build/`).

- If `my-setup.md` exists, read it: it holds this user's own decisions, deadline and extra rules, and it wins over the defaults. It is private and git-ignored. If it does not exist, the skill creates it from `setup.example.md`.
- `agents/carefirst/` is a finished example (a fictional clinic). Copy it; do not edit it for a new client.
- `LESSONS.md` lists bugs already found. Add one line for each new one.

## How we build
- Create and update agents with `python3 agent.py` (standard library only), not by clicking. Use the browser for login, Chat tests and Call History.
- One folder per agent in `agents/<name>/`: `config.json`, `prompt.md`, `lang/*.md`, `tools/*.json`. Tool files use the dashboard's "Write manually" shape, so they also paste into Bolna.
- `python3 agent.py voices <lang>` lists voice ids for a language, native speakers first.
- Secrets live only in `.env`. Files use `${NAME}` placeholders. Never commit or print a key.

## What makes an agent hard to break
- Verify the caller with every factor the brief names before saying any detail. Confirm by name only when there is a single factor.
- Before a write, read back the ID of the thing being changed, one character at a time, and wait for a clear yes. Act only on IDs the lookup returned for this caller.
- Handle 401, 404, 409, 422, 500 and slow replies out loud: apologise, then offer a person.
- Emergency: give the local emergency number and transfer.
- Run `.claude/skills/voice-agent-build/references/battery.md` before handing over, and log fails honestly.

## Practice sandbox used by the example
- The clinic example calls the Mesa Voice Sandbox API, `https://api-production-ace1b4c4.up.railway.app/v1` (health `/v1/health`, spec `/openapi.json`). You need your own key for it; without one, point the tools at your own API.
- `X-Mesa-Soft-Errors: 1` makes errors come back as HTTP 200 with `error`, `message` and `status`, so the model can read them. This header is specific to this sandbox.
- Every reply has a `message` written to be spoken. Writes are not saved, so a new booking never shows in a later lookup.

## Bolna facts we confirmed
- API base `https://api.bolna.ai`, `Authorization: Bearer <key>`. `GET /user/me` checks the key and the wallet.
- Create `POST /v2/agent`, update `PUT /v2/agent/{id}`, get `GET /v2/agent/{id}`, list calls `GET /v2/agent/{id}/executions`, per-turn latency `GET /executions/{id}/debug`, phone call `POST /call`.
- Custom tool in the API = `api_tools.tools[]` (name, description, parameters, key `custom_task`, pre_call_message) + `api_tools.tools_params[name]` (method, url, param, api_token, headers). `agent.py` splits our tool files into that.
- Transfer = tool with `key: transfer_call`, param `{"call_transfer_number": "+91…", "call_sid": "%(call_sid)s"}`. It only works on a real phone call, not in Chat.
- gpt-4.1-mini works until 31 Dec 2026 (Bolna moves it to Gemma 4). GPT-5 models need temperature 1.
