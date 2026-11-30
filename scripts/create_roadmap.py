#!/usr/bin/env python3
"""Create milestones, labels and issues from roadmap-draft.md. Resumable.
Usage: create_roadmap.py dry | labels | milestones | issues | links | assign
"""
import json, re, subprocess, sys, time, datetime as dt, os

REPO = "ForesightAfrica/.github"
SD = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(SD, "..", "docs", "roadmap.md")
STATE = os.path.join(SD, ".roadmap-state.json")

MONTH_YEAR = {"Dec": 2026, "Jan": 2027, "Feb": 2027, "Mar": 2027, "Apr": 2027, "May": 2027, "Jun": 2027}
TRACK = {"K": ("track:prediction", "Prediction engine (Kwaku)"),
         "S": ("track:ingestion", "Ingestion (Sylvester)"),
         "M": ("track:platform", "Platform and outputs (Mawuli)")}
ASSIGNEES = {"K": "KB19999", "S": "sylvesterakrong", "M": "prince-kd"}
KNOWN = ["hard-rule", "spec-decision", "risk-tripwire", "gate-1", "gate-2", "gate-3"]

MILESTONES = [
    ("M0 Phase 0: Contract freeze", "2026-12-15", "Contracts, rubric v0.2 and ontology frozen after review by all three owners."),
    ("M1 Phase 1: Thin slice", "2027-02-10", "Ingest to graph edges, baseline forecasts, plain-text brief."),
    ("G1 Gate 1", "2027-02-10", "Field-level extraction accuracy >= 85% on gold set AND >= 60% of priority links have a Tier A or B edge."),
    ("M2 Phase 2: Scenarios", "2027-04-07", "Shock propagation, intervals, number validator, review queue."),
    ("G2 Gate 2", "2027-04-07", "Baseline beats naive benchmark on >= 60% of backtested series."),
    ("M3 Phase 3: Validation", "2027-06-02", "Expert-panel review, held-out backtests, revision."),
    ("G3 Gate 3", "2027-06-02", "Three named domain experts review the briefs and find no critical flaw."),
]
PHASE_MS = {0: "M0 Phase 0: Contract freeze", 1: "M1 Phase 1: Thin slice", 2: "M2 Phase 2: Scenarios", 3: "M3 Phase 3: Validation"}
GATE_MS = {"gate-1": "G1 Gate 1", "gate-2": "G2 Gate 2", "gate-3": "G3 Gate 3"}

LABELS = [
    ("track:prediction", "1d76db", "Prediction engine (Kwaku)"),
    ("track:ingestion", "0e8a16", "Ingestion (Sylvester)"),
    ("track:platform", "5319e7", "Platform and outputs (Mawuli)"),
    ("phase-0", "c5def5", "Phase 0 Foundations"), ("phase-1", "c5def5", "Phase 1 Thin slice"),
    ("phase-2", "c5def5", "Phase 2 Scenarios"), ("phase-3", "c5def5", "Phase 3 Validation"),
    ("gate-1", "fbca04", "Gate 1 (week 10)"), ("gate-2", "fbca04", "Gate 2 (week 18)"), ("gate-3", "fbca04", "Gate 3 (week 26)"),
    ("spec-decision", "d93f0b", "Decision that changes a contract or spec"),
    ("build", "bfdadc", "Implementation work"),
    ("risk-tripwire", "b60205", "Kill or pivot criterion check"),
    ("hard-rule", "000000", "Enforces a WP 12.1 hard rule"),
    ("cross-track", "e99695", "Depends on another track's issue"),
]


def gh(method, path, payload=None):
    cmd = ["gh", "api", "-X", method, path]
    if payload is not None:
        cmd += ["--input", "-"]
    r = subprocess.run(cmd, input=json.dumps(payload) if payload is not None else None,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"{method} {path} failed: {r.stdout} {r.stderr}")
    return json.loads(r.stdout) if r.stdout.strip() else {}


def parse():
    items, phase, track_h = [], None, None
    for line in open(SRC, encoding="utf-8"):
        h = re.match(r"^## Phase (\d)", line)
        if h:
            phase = int(h.group(1)); continue
        if line.startswith("# TRACK"):
            phase = None; continue
        m = re.match(r"^- \*\*([KSM]-\d+) (.+?)\*\* \| (?:\w{3} )?(\d+) (\w{3}) \| (.*?) \| (.*)$", line.rstrip("\n"))
        if not m:
            continue
        iid, title, day, mon, dep, done = m.groups()
        due = dt.datetime.strptime(f"{day} {mon} {MONTH_YEAR[mon]}", "%d %b %Y").date()
        labels = [l for l in KNOWN if f"`{l}`" in done]
        for l in KNOWN:
            done = done.replace(f"`{l}`. ", "").replace(f"`{l}`", "")
        done = done.strip()
        if "spec-decision" not in labels and "risk-tripwire" not in labels:
            labels.append("build")
        if "⇄" in dep:
            labels.append("cross-track")
        labels += [TRACK[iid[0]][0], f"phase-{phase}"]
        gate = next((l for l in labels if l.startswith("gate-")), None)
        ms = GATE_MS[gate] if gate else PHASE_MS[phase]
        items.append(dict(id=iid, title=title, due=due, dep=dep.replace("⇄ ", "").strip(), done=done,
                          labels=labels, milestone=ms, phase=phase))
    return items


_STARTS = None


def start_of(iid):
    global _STARTS
    if _STARTS is None:
        from create_project import compute
        _STARTS = {r[0]: r[1] for r in compute()[0]}
    return _STARTS[iid]


def body(it, numbers=None):
    dep = it["dep"]
    if numbers:
        dep = re.sub(r"[KSM]-\d+", lambda m: f"{m.group(0)} (#{numbers[m.group(0)]})" if m.group(0) in numbers else m.group(0), dep)
    dep = "None" if dep.lower() == "none" else dep
    return (f"**Track:** {TRACK[it['id'][0]][1]}\n"
            f"**Start date:** {start_of(it['id']).strftime('%a %d %b %Y')} (derived from dependencies)\n"
            f"**Target date:** {it['due'].strftime('%a %d %b %Y')}\n"
            f"**Depends on:** {dep}\n\n"
            f"### Done when\n{it['done']}\n\n"
            f"---\nSource: `docs/roadmap.md` (roadmap v2, anchored on Wed 2 Dec 2026 as day 1). "
            f"Dates inside a phase are proposals; phase and gate dates come from the White Paper v2.0.")


def load():
    return json.load(open(STATE)) if os.path.exists(STATE) else {"milestones": {}, "issues": {}}


def save(s):
    json.dump(s, open(STATE, "w"), indent=1)


def main(mode):
    items = parse()
    if mode == "dry":
        print(len(items), "items")
        from collections import Counter
        print(Counter(i["milestone"] for i in items))
        print(Counter(l for i in items for l in i["labels"]))
        print(json.dumps({**items[0], "due": str(items[0]["due"])}, indent=1, ensure_ascii=False))
        print(body(items[0]))
        return
    s = load()
    if mode == "labels":
        existing = {l["name"] for l in gh("GET", f"repos/{REPO}/labels?per_page=100")}
        for n, c, d in LABELS:
            if n in existing:
                print("exists", n); continue
            gh("POST", f"repos/{REPO}/labels", {"name": n, "color": c, "description": d}); print("label", n)
    elif mode == "milestones":
        existing = {m["title"]: m["number"] for m in gh("GET", f"repos/{REPO}/milestones?state=all&per_page=100")}
        for t, d, desc in MILESTONES:
            if t in existing:
                s["milestones"][t] = existing[t]; print("exists", t); continue
            r = gh("POST", f"repos/{REPO}/milestones", {"title": t, "due_on": f"{d}T12:00:00Z", "description": desc})
            s["milestones"][t] = r["number"]; print("milestone", t, r["number"])
        save(s)
    elif mode == "issues":
        for it in items:
            if it["id"] in s["issues"]:
                continue
            r = gh("POST", f"repos/{REPO}/issues", {"title": f"{it['id']} {it['title']}", "body": body(it),
                   "labels": it["labels"], "milestone": s["milestones"][it["milestone"]],
                   "assignees": [ASSIGNEES[it["id"][0]]]})
            s["issues"][it["id"]] = r["number"]; save(s)
            print(it["id"], "->", r["number"]); time.sleep(1.2)
    elif mode == "assign":
        for it in items:
            who = ASSIGNEES[it["id"][0]]
            r = gh("PATCH", f"repos/{REPO}/issues/{s['issues'][it['id']]}", {"assignees": [who]})
            ok = who.lower() in [a["login"].lower() for a in r.get("assignees", [])]
            print(it["id"], who, "ok" if ok else "NOT ASSIGNED"); time.sleep(0.6)
    elif mode == "links":
        for it in items:
            gh("PATCH", f"repos/{REPO}/issues/{s['issues'][it['id']]}", {"body": body(it, s["issues"])})
            print("linked", it["id"]); time.sleep(0.6)


if __name__ == "__main__":
    main(sys.argv[1])
