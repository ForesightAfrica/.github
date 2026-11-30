#!/usr/bin/env python3
"""Build the ForeSight roadmap GitHub Project (v2) from the issues already created.
Usage: create_project.py dry | run
  dry  computes Start/Target dates from docs/roadmap.md and prints them (no network).
  run  creates the project, Start/Target date fields, adds issues, sets dates. Resumable.
Prereq for run: gh auth refresh -s project,read:project   (run on a machine with a normal gh login)
Start = max(phase start, latest Target among the item's dependencies), capped at Target.
Views (Roadmap/Board/Table) cannot be created via the CLI; see docs/project-setup.md.
"""
import datetime as dt, json, os, re, subprocess, sys, time
from create_roadmap import parse, REPO

OWNER = os.environ.get("PROJECT_OWNER", "ForesightAfrica")  # use "@me" for a personal project
TITLE = "ForeSight roadmap"
PHASE_START = {0: dt.date(2026, 12, 2), 1: dt.date(2026, 12, 16), 2: dt.date(2027, 2, 11), 3: dt.date(2027, 4, 8)}


def deps_of(text):
    ids = set()
    for p, lo, hi in re.findall(r"([KSM])-(\d+)\.\.(?:[KSM]-)?(\d+)", text):
        ids |= {f"{p}-{n:02d}" for n in range(int(lo), int(hi) + 1)}
    text = re.sub(r"[KSM]-\d+\.\.(?:[KSM]-)?\d+", "", text)
    ids |= set(re.findall(r"[KSM]-\d+", text))
    return ids


def compute():
    items = parse()
    by = {i["id"]: i for i in items}
    rows, warnings = [], []
    for i in items:
        start = PHASE_START[i["phase"]]
        for d in sorted(deps_of(i["dep"])):
            if d not in by:
                warnings.append(f"{i['id']}: dependency {d} not in roadmap"); continue
            if by[d]["due"] > i["due"]:
                warnings.append(f"{i['id']} ({i['due']}) is due before its dependency {d} ({by[d]['due']})")
            start = max(start, by[d]["due"])
        rows.append((i["id"], min(start, i["due"]), i["due"], i["title"]))
    return rows, warnings


def sh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"gh {' '.join(args)}: {r.stderr or r.stdout}")
    return json.loads(r.stdout) if r.stdout.strip().startswith(("{", "[")) else r.stdout


def run(rows):
    pn = os.environ.get("PROJECT_NUMBER")  # e.g. 4 to use an existing project
    if pn:
        proj = sh("project", "view", pn, "--owner", OWNER, "--format", "json")
    else:
        projs = sh("project", "list", "--owner", OWNER, "--limit", "100", "--format", "json")["projects"]
        proj = next((p for p in projs if p["title"] == TITLE), None) or \
            sh("project", "create", "--owner", OWNER, "--title", TITLE, "--format", "json")
    num, pid = str(proj["number"]), proj["id"]
    print("project", num, proj.get("url", ""))
    try:
        sh("project", "link", num, "--owner", OWNER, "--repo", REPO.split("/")[1])
    except RuntimeError as e:
        print("link skipped:", str(e)[:120])
    existing_fields = {f["name"].lower(): f["id"] for f in sh("project", "field-list", num, "--owner", OWNER, "--format", "json")["fields"]}
    fields = {}
    for name, aliases in (("Start", ("start", "start date")), ("Target", ("target", "target date", "end", "end date"))):
        hit = next((existing_fields[a] for a in aliases if a in existing_fields), None)
        fields[name] = hit or sh("project", "field-create", num, "--owner", OWNER, "--name", name,
                                 "--data-type", "DATE", "--format", "json")["id"]
    issues = {}
    for page in range(1, 6):
        for x in sh("api", f"repos/{REPO}/issues?state=all&per_page=100&page={page}"):
            m = re.match(r"^([KSM]-\d+) ", x["title"])
            if m and "pull_request" not in x:
                issues[m.group(1)] = x["html_url"]
    existing = {it["content"]["url"]: it["id"] for it in
                sh("project", "item-list", num, "--owner", OWNER, "--limit", "500", "--format", "json")["items"]
                if it.get("content") and it["content"].get("url")}
    for iid, start, due, _ in rows:
        url = issues.get(iid)
        if not url:
            print("MISSING issue", iid); continue
        item = existing.get(url) or sh("project", "item-add", num, "--owner", OWNER, "--url", url, "--format", "json")["id"]
        for fname, d in (("Start", start), ("Target", due)):
            sh("project", "item-edit", "--id", item, "--project-id", pid, "--field-id", fields[fname], "--date", str(d))
        print(iid, start, "->", due); time.sleep(0.5)


if __name__ == "__main__":
    rows, warnings = compute()
    if sys.argv[1] == "dry":
        for iid, s, d, t in rows:
            print(f"{iid:5} {s} -> {d}  ({(d - s).days:>3}d)  {t[:55]}")
        print(f"\n{len(rows)} items; {len(warnings)} warnings")
        for w in warnings:
            print("WARN", w)
    else:
        run(rows)
