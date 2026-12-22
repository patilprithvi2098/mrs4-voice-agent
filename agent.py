#!/usr/bin/env python3
"""Create, update, call and measure a Bolna voice agent from files in agents/<name>/.

Usage (from this folder):
  python3 agent.py check                      # is the Bolna key valid? wallet balance
  python3 agent.py build  carefirst           # print the JSON that would be sent (secrets masked)
  python3 agent.py deploy carefirst           # create the agent, or update it if agent_id.txt exists
  python3 agent.py call   carefirst +91XXXXXXXXXX   # agent rings this phone
  python3 agent.py calls  carefirst           # recent calls: id, status, seconds, cost
  python3 agent.py latency <execution_id> [...]     # per-hop latency, median and worst, tool times
  python3 agent.py voices kn [cartesia] [sonic-3.6]  # voice ids for a language (native speakers first)

Secrets come from .env and replace ${NAME} in the files. BOLNA_API_KEY is required; add any others your tools use.
Standard library only: nothing to install.
"""
import json, os, re, statistics, sys, urllib.error, urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
API = "https://api.bolna.ai"


def load_env():
    env = dict(os.environ)
    f = ROOT / ".env"
    if f.exists():
        for line in f.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return env


ENV = load_env()
SECRETS_USED = set()


def fill(text):
    """Replace ${NAME} with the value from .env; stop if one is missing."""
    def sub(m):
        if m[1] not in ENV:
            sys.exit(f"Missing {m[1]} in .env")
        SECRETS_USED.add(m[1])
        return ENV[m[1]]
    return re.sub(r"\$\{([A-Z_]+)\}", sub, text)


def api(method, path, body=None):
    key = ENV.get("BOLNA_API_KEY") or sys.exit("Missing BOLNA_API_KEY in .env")
    req = urllib.request.Request(API + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        sys.exit(f"Bolna {method} {path} -> HTTP {e.code}: {e.read().decode()[:1500]}")


def build(name):
    d = ROOT / "agents" / name
    cfg = json.loads(fill((d / "config.json").read_text()))
    tools, params = [], {}
    for f in sorted((d / "tools").glob("*.json")):
        # Tool files use the dashboard "Write manually" shape; the API splits it in two.
        t = json.loads(fill(f.read_text()))
        value = t.pop("value")
        tools.append(t)
        params[t["name"]] = value
    task = cfg["agent_config"]["tasks"][0]
    task["tools_config"]["api_tools"] = {"tools": tools, "tools_params": params} if tools else None
    prompt = fill((d / "prompt.md").read_text())
    cfg["agent_prompts"] = {"task_1": {"system_prompt": prompt}}
    # Each language's prompt = the shared rules + lang/<code>.md, so safety rules live in one file.
    for code, lang in (task["tools_config"].get("multilingual_config") or {}).get("languages", {}).items():
        extra = d / "lang" / f"{code}.md"
        lang["system_prompt"] = prompt + (fill(extra.read_text()) if extra.exists() else "")
    return cfg


def masked(obj):
    s = json.dumps(obj, indent=2, ensure_ascii=False)
    # Hide every value the files pull in through ${NAME}, not just a fixed list.
    for k in SECRETS_USED:
        if ENV[k]:
            s = s.replace(ENV[k], f"<{k}>")
    return s


def agent_id(name):
    f = ROOT / "agents" / name / "agent_id.txt"
    return f.read_text().strip() if f.exists() else None


def main(argv):
    if not argv:
        sys.exit(__doc__)
    cmd, args = argv[0], argv[1:]
    if cmd == "check":
        me = api("GET", "/user/me")
        print(json.dumps({k: me.get(k) for k in ("name", "email", "wallet", "concurrency") if k in me} or me, indent=2))
    elif cmd == "build":
        print(masked(build(args[0])))
    elif cmd == "deploy":
        name, body, aid = args[0], build(args[0]), agent_id(args[0])
        if aid:
            api("PUT", f"/v2/agent/{aid}", body)
            print(f"Updated agent {aid}")
        else:
            aid = api("POST", "/v2/agent", body)["agent_id"]
            (ROOT / "agents" / name / "agent_id.txt").write_text(aid + "\n")
            print(f"Created agent {aid} (saved to agents/{name}/agent_id.txt)")
        print(f"Open: https://platform.bolna.ai/agent/{aid}")
    elif cmd == "call":
        aid = agent_id(args[0]) or sys.exit("Deploy first")
        print(json.dumps(api("POST", "/call", {"agent_id": aid, "recipient_phone_number": args[1]}), indent=2))
    elif cmd == "calls":
        aid = agent_id(args[0]) or sys.exit("Deploy first")
        res = api("GET", f"/v2/agent/{aid}/executions?page_size=25")
        for e in res.get("data", res if isinstance(res, list) else []):
            print(e.get("id"), e.get("provider"), e.get("status"), f'{e.get("conversation_duration") or 0:.0f}s',
                  "cost:", e.get("total_cost"), e.get("termination_reason"), (e.get("created_at") or "")[:19])
    elif cmd == "latency":
        latency(args)
    elif cmd == "voices":
        voices(*args)
    else:
        sys.exit(__doc__)


def voices(lang, provider="cartesia", model=None):
    """Voices Bolna offers for a language; native speakers first. Copy voice_id into config.json."""
    res = api("GET", f"/api/v1/voice-config/tts?language={lang}")
    p = next((p for p in res["providers"] if p["slug"] == provider), None) or sys.exit(
        f"{provider} has no {lang}. Providers: " + ", ".join(p["slug"] for p in res["providers"] if p["models"]))
    ms = [m for m in p["models"] if m.get("is_supported") and not m.get("is_deprecated")]
    m = next((m for m in ms if m["model_id"] == model), None) if model else max(ms, key=lambda m: m["model_id"])
    m or sys.exit(f"Models for {provider}: " + ", ".join(m["model_id"] for m in ms))
    items = api("GET", f"/api/v1/voice-config/tts/voices?language={lang}&provider_id={p['id']}&model_id={m['id']}&page_size=100")["items"]
    print(f"{provider} {m['model_id']} for {lang}: {len(items)} voices (native first)")
    for v in sorted(items, key=lambda v: not v.get("is_native")):
        print(f"  {'native ' if v.get('is_native') else '       '}{v.get('gender') or '':7} {v['voice_id']}  {v['name']}")


HOPS = ["asr_end_to_user_end_ms", "llm_start_to_asr_end_ms", "tts_start_to_llm_start_ms", "agent_speech_to_tts_start_ms"]


def latency(exec_ids):
    """Reply delay per turn = sum of the four hops from caller stops to agent speaks."""
    totals, hops, tools = [], {h: [] for h in HOPS}, []
    for eid in exec_ids:
        prog = (api("GET", f"/executions/{eid}/debug?include=progression").get("progression") or {})
        for t in prog.get("turns", []):
            parts = [t[h] for h in HOPS if isinstance(t.get(h), (int, float))]
            for h in HOPS:
                if isinstance(t.get(h), (int, float)):
                    hops[h].append(t[h])
            if len(parts) == len(HOPS):
                totals.append(sum(parts))
        tools += [x["tool_latency_ms"] for x in prog.get("transcript", []) if isinstance(x.get("tool_latency_ms"), (int, float))]

    def row(label, xs):
        if xs:
            print(f"{label:32} n={len(xs):3}  median={statistics.median(xs):6.0f} ms  worst={max(xs):6.0f} ms")
    row("reply delay (caller->agent)", totals)
    for h in HOPS:
        row("  " + h, hops[h])
    row("tool call", tools)
    if not totals:
        print("No per-turn latency found. Run: python3 agent.py calls <name>, then pass a completed call id.")


if __name__ == "__main__":
    main(sys.argv[1:])
