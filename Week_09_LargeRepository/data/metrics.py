"""
Meranie spotreby tokenov a času inferencie pre jednotlivé otázky (úlohy 1-4).

Zdroj dát: transkript Claude Code session (~/.claude/projects/<projekt>/<session>.jsonl).
Každá odpoveď modelu tam má `usage` (tokeny) a `requestRef` na záznam `api-request`
(čas odoslania požiadavky). Z toho počítame:
  - tokeny (input, output, cache, thinking) – deduplikované podľa requestId,
  - model_time_s  = súčet (posledný blok odpovede - odoslanie požiadavky) cez všetky API volania,
  - wall_clock_s  = čas od `start` po `finish` (vrátane behu nástrojov).

Použitie:
  python metrics.py start  --task 1 --qid q1 [--question "text/skratka otázky"]
  ... (Claude rieši otázku) ...
  python metrics.py finish --task 1 --qid q1 --answer-file answers/task1/q1.md [--notes "..."]
  python metrics.py summary
"""
import argparse
import glob
import json
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(HERE, "results.json")
STATE_FILE = os.path.join(HERE, ".metrics_state.json")
PROJECTS_DIR = os.path.join(os.path.expanduser("~"), ".claude", "projects")


def now_iso():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def parse_ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def load_json(path, default):
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return default


def save_json(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def project_transcript_dir():
    # Claude Code nahrádza všetky ne-alfanumerické ASCII znaky pomlčkou
    key = "".join(c if (c.isascii() and c.isalnum()) else "-" for c in HERE)
    d = os.path.join(PROJECTS_DIR, key)
    if not os.path.isdir(d):
        sys.exit(f"Nenašiel som priečinok transkriptov: {d}")
    return d


def transcript_files(session=None):
    d = project_transcript_dir()
    if session:
        main = [os.path.join(d, session + ".jsonl")]
    else:  # najnovšie upravený transkript = aktuálna session
        mains = glob.glob(os.path.join(d, "*.jsonl"))
        main = [max(mains, key=os.path.getmtime)]
    sid = os.path.splitext(os.path.basename(main[0]))[0]
    # transkripty subagentov (ak existujú)
    subs = glob.glob(os.path.join(d, sid, "**", "*.jsonl"), recursive=True)
    return sid, main + subs


def measure(start, end, session=None):
    sid, files = transcript_files(session)
    t0, t1 = parse_ts(start), parse_ts(end)
    api_req_ts = {}
    requests = {}  # requestId -> info
    for path in files:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    d = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if d.get("type") == "api-request" and d.get("timestamp"):
                    api_req_ts[d["id"]] = parse_ts(d["timestamp"])
                if d.get("type") != "assistant":
                    continue
                msg = d.get("message") or {}
                usage = msg.get("usage")
                ts = d.get("timestamp")
                if not usage or not ts:
                    continue
                t = parse_ts(ts)
                if not (t0 <= t <= t1):
                    continue
                rid = d.get("requestId") or msg.get("id")
                r = requests.setdefault(rid, {"usage": usage, "ref": d.get("requestRef"),
                                              "first": t, "last": t, "model": msg.get("model"),
                                              "sidechain": d.get("isSidechain", False)})
                r["usage"] = usage  # posledný blok má finálny usage
                r["first"], r["last"] = min(r["first"], t), max(r["last"], t)

    tok = dict(input=0, output=0, cache_creation_input=0, cache_read_input=0, thinking=0)
    model_time = 0.0
    models = set()
    for r in requests.values():
        u = r["usage"]
        tok["input"] += u.get("input_tokens", 0) or 0
        tok["output"] += u.get("output_tokens", 0) or 0
        tok["cache_creation_input"] += u.get("cache_creation_input_tokens", 0) or 0
        tok["cache_read_input"] += u.get("cache_read_input_tokens", 0) or 0
        tok["thinking"] += (u.get("output_tokens_details") or {}).get("thinking_tokens", 0) or 0
        sent = api_req_ts.get(r["ref"])
        if sent and sent <= r["last"]:
            model_time += (r["last"] - sent).total_seconds()
        if r["model"]:
            models.add(r["model"])
    tok["total_input"] = tok["input"] + tok["cache_creation_input"] + tok["cache_read_input"]
    tok["total"] = tok["total_input"] + tok["output"]
    return {
        "session_id": sid,
        "models": sorted(models),
        "api_requests": len(requests),
        "tokens": tok,
        "model_time_s": round(model_time, 2),
        "wall_clock_s": round((t1 - t0).total_seconds(), 2),
    }


def empty_data():
    return {
        "schema_version": 1,
        "description": "Odpovede, spotreba tokenov a čas inferencie pre úlohy 1-4.",
        "fields": {
            "tokens.input": "neukešované vstupné tokeny",
            "tokens.cache_creation_input": "vstupné tokeny zapísané do prompt cache",
            "tokens.cache_read_input": "vstupné tokeny prečítané z prompt cache",
            "tokens.total_input": "súčet všetkých vstupných tokenov",
            "tokens.output": "výstupné tokeny (vrátane thinking)",
            "tokens.thinking": "z toho thinking tokeny",
            "model_time_s": "súčet času generovania cez všetky API volania",
            "wall_clock_s": "celkový čas od začiatku po koniec otázky (vrátane nástrojov)",
        },
        "tasks": {},
    }


def recompute_totals(task):
    keys = ["input", "output", "cache_creation_input", "cache_read_input", "thinking",
            "total_input", "total"]
    tot = {k: 0 for k in keys}
    mt = wc = req = 0
    for e in task["entries"]:
        m = e["metrics"]
        for k in keys:
            tot[k] += m["tokens"].get(k, 0)
        mt += m["model_time_s"]
        wc += m["wall_clock_s"]
        req += m["api_requests"]
    task["totals"] = {"questions": len(task["entries"]), "api_requests": req, "tokens": tot,
                      "model_time_s": round(mt, 2), "wall_clock_s": round(wc, 2)}


def cmd_start(a):
    state = load_json(STATE_FILE, {})
    state[f"{a.task}/{a.qid}"] = {"started_at": now_iso(), "question": a.question}
    save_json(STATE_FILE, state)
    print(f"Štart merania: task {a.task}, {a.qid} @ {state[f'{a.task}/{a.qid}']['started_at']}")


def cmd_finish(a):
    state = load_json(STATE_FILE, {})
    key = f"{a.task}/{a.qid}"
    if key not in state:
        sys.exit(f"Chýba start pre {key}")
    st = state.pop(key)
    end = now_iso()
    metrics = measure(st["started_at"], end, a.session)

    answer = a.answer
    if a.answer_file:
        with open(a.answer_file, encoding="utf-8") as f:
            answer = f.read()

    data = load_json(DATA_FILE, empty_data())
    tkey = f"task_{a.task}"
    task = data["tasks"].setdefault(tkey, {"title": a.task_title or "", "entries": []})
    if a.task_title:
        task["title"] = a.task_title
    entry = {
        "question_id": a.qid,
        "question": st.get("question") or a.question or "",
        "answer": answer or "",
        "answer_file": os.path.relpath(a.answer_file, HERE) if a.answer_file else None,
        "started_at": st["started_at"],
        "finished_at": end,
        "metrics": metrics,
        "notes": a.notes or "",
    }
    task["entries"] = [e for e in task["entries"] if e["question_id"] != a.qid] + [entry]
    recompute_totals(task)
    save_json(DATA_FILE, data)
    save_json(STATE_FILE, state)
    m = metrics
    print(f"Uložené {tkey}/{a.qid}: {m['tokens']['total']} tokenov "
          f"(in {m['tokens']['total_input']}, out {m['tokens']['output']}), "
          f"{m['api_requests']} API volaní, model {m['model_time_s']} s, wall {m['wall_clock_s']} s")


def cmd_summary(a):
    data = load_json(DATA_FILE, empty_data())
    for tkey, task in sorted(data["tasks"].items()):
        t = task["totals"]
        print(f"{tkey} ({task.get('title','')}): {t['questions']} otázok, "
              f"{t['tokens']['total']} tokenov, model {t['model_time_s']} s, wall {t['wall_clock_s']} s")
        for e in task["entries"]:
            m = e["metrics"]
            print(f"   {e['question_id']}: {m['tokens']['total']} tok, out {m['tokens']['output']}, "
                  f"model {m['model_time_s']} s, wall {m['wall_clock_s']} s")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("start")
    s.add_argument("--task", required=True)
    s.add_argument("--qid", required=True)
    s.add_argument("--question")
    s.set_defaults(fn=cmd_start)
    f = sp.add_parser("finish")
    f.add_argument("--task", required=True)
    f.add_argument("--qid", required=True)
    f.add_argument("--task-title")
    f.add_argument("--question")
    f.add_argument("--answer")
    f.add_argument("--answer-file")
    f.add_argument("--notes")
    f.add_argument("--session", help="ID session (predvolene najnovšia)")
    f.set_defaults(fn=cmd_finish)
    sm = sp.add_parser("summary")
    sm.set_defaults(fn=cmd_summary)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
