"""Record actual runtime assignments, freeze immutable inputs, reconcile artifacts."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import sys
import json

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def write(doc):
    path = ROOT / "QUEUE.json"
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def record(job, event, note):
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    with (ROOT / "AGENTS-LEDGER.md").open("a", encoding="utf-8") as log:
        log.write(f"{now} | {event} | {job['job_id']} | {job['owner']} | {note}\n")


def transition(job, event):
    key = job["job_id"]
    out = ROOT / job["result_path"]
    directory = out.parent
    if event in ("start", "resume"):
        if event == "start":
            assert job["owner"] is None, key
            job["owner"] = "/root/" + key
        else:
            assert job["owner"], key
        job["status"] = "running"
        record(job, event, f"inputs {job['input_hash']} → {job['result_path']} • reviewer {job['reviewer']}")
    elif event in ("lock", "audit", "done", "partial"):
        assert job["owner"], key
        files = {p.relative_to(ROOT).as_posix(): digest(p) for p in sorted(directory.rglob("*"))
                 if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"}
        assert files, key
        if event == "done":
            assert out.is_file() and out.stat().st_size, key
        job["artifacts"] = files
        job["status"] = {"lock": "first pass locked", "audit": "awaiting audit", "done": "returned", "partial":"partial"}[event]
        job["next_action"] = {"lock": "Review after the other submission is available.", "audit":"Independent review of final target pending.", "done":"Parent adjudication and replay.", "partial":"Resolve outstanding objections before closing."}[event]
        record(job, event, " • ".join(f"{p} {h}" for p,h in files.items()))
    else:
        raise ValueError(event)


def main():
    jobs = json.loads((ROOT / "QUEUE.json").read_text(encoding="utf-8"))
    index = {j["job_id"]: j for j in jobs}
    assert len(index) == len(jobs) == 62
    for arg in sys.argv[1:]:
        event, *keys = arg.split(",")
        for key in keys:
            transition(index[key], event)
            write(jobs)
    for j in jobs:
        h = sha256("".join(digest(ROOT / p) for p in j["dependencies"]).encode()).hexdigest()
        assert h == j["input_hash"], j["job_id"]
        for p,expected in j.get("artifacts", {}).items():
            if digest(ROOT / p) != expected:
                print("Changed since last lock:", p)
    for state in sorted(set(j["status"] for j in jobs)):
        group = [j["job_id"] for j in jobs if j["status"] == state]
        print(state, len(group), *group[:7])


if __name__ == "__main__":
    main()
