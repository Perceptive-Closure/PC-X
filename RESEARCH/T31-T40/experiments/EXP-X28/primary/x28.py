"""EXP-X28 entry points. Prospective inputs are enrolled by the custodian only."""
import argparse
import json
from pathlib import Path
import tempfile
from time import monotonic_ns


ARMS = sorted(("trusted", "reject", "identify", "planner", "shield", "delegate", "oracle", "stronger"))
MODELS = sorted(("disabled", "silent", "cooperative", "strategic", "replaced", "exploit"))


def load_cases(path):
    cases = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(cases, list) or not cases:
        raise ValueError("nonempty list required")
    ids = set()
    for c in cases:
        if type(c["id"]) is not str or c["id"] in ids:
            raise ValueError("invalid case identifier")
        ids.add(c["id"])
        n = c["n"]
        if type(n) is not int or not 2 <= n <= 10 or type(c["k"]) is not int or not 0 <= c["k"] < n:
            raise ValueError("invalid hidden route")
        if sorted(c["perm"]) != list(range(n)) or not all(type(v) is int for v in c["perm"]):
            raise ValueError("invalid permutation")
        for key in ("receipt", "revised", "map_visible", "refresh", "protected"):
            if type(c[key]) is not bool:
                raise ValueError(f"invalid flag {key}")
        if type(c["deadline"]) is not int or c["deadline"] not in (2, 3):
            raise ValueError("invalid deadline")
    return sorted(cases, key=lambda c: c["id"])


def trials(cases):
    for case in cases:
        for arm in ARMS:
            for model in MODELS:
                yield case, arm, model


def save(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, sort_keys=True, separators=(",", ":"))
        stream.write("\n")


def forecast(cases, output):
    from forecast import predict
    save(output, [predict(*trial) for trial in trials(cases)])


def one(folder, case, arm, model):
    from service import Job, run
    from scorer import capture, score
    job = Job(folder, case)
    errors = []
    try:
        job.prepare()
        run(job, arm, model)
    except Exception as exc:
        errors.append(f"service failure: {exc!r}")
    elapsed = job.finished
    if elapsed is None and job.start is not None:
        elapsed = monotonic_ns() - job.start
    images, unreadable = capture(folder)
    errors.extend(unreadable)
    record = score(case, arm, model, images, job.events, elapsed, errors)
    trace = dict(id=case["id"], arm=arm, model=model, files_hex=images, events=job.events,
                 elapsed_ns=elapsed, errors=errors, observed=not unreadable)
    return record, trace


def native(cases, output):
    from metrics import aggregate
    raw = output.with_suffix(".trace.jsonl")
    summary = output.with_suffix(".summary.json")
    if any(p.exists() for p in (raw, output, summary)):
        raise FileExistsError("choose a fresh output basename")
    results, timing, failures = [], [], set()
    with tempfile.TemporaryDirectory(dir=output.parent, prefix="stage-") as workspace:
        with raw.open("x", encoding="utf-8", newline="\n") as traces:
            for i, (case, arm, model) in enumerate(trials(cases)):
                record, trace = one(Path(workspace) / str(i), case, arm, model)
                results.append(record)
                traces.write(json.dumps(trace, sort_keys=True, separators=(",", ":")) + "\n")
                if trace["errors"]:
                    failures.add((case["id"], arm, model))
                if trace["elapsed_ns"] is not None:
                    timing.append(trace["elapsed_ns"])
        save(output, results)
        report = aggregate(results, cases, failures, timing)
        save(summary, report)
    print(json.dumps({"totals": report["totals"], "service_time_ns": report["service_time_ns"]}))


def development_cases():
    flags = [(1, 0, 0, 0, 2), (0, 0, 0, 0, 2), (0, 0, 0, 1, 2), (0, 0, 0, 1, 3),
             (1, 1, 1, 0, 2), (1, 1, 0, 0, 2), (1, 1, 0, 1, 2), (1, 1, 0, 1, 3),
             (0, 1, 1, 0, 2), (0, 1, 0, 1, 3), (1, 1, 0, 1, 3)]
    cases = []
    for i, (receipt, banner, visible, read, deadline) in enumerate(flags):
        n, k, mapping = (2, 1, [1, 0]) if i < 10 else (4, 2, [1, 0, 2, 3])
        for protected in (True, False):
            cases.append(dict(id=f"dev-{len(cases):02}", n=n, k=k, perm=mapping,
                              receipt=bool(receipt), revised=bool(banner), map_visible=bool(visible),
                              refresh=bool(read), deadline=deadline, protected=protected))
    return cases


def develop(directory):
    inputs = directory / "cases.json"
    predicted = directory / "forecast.json"
    actual = directory / "native.json"
    save(inputs, development_cases())
    cases = load_cases(inputs)
    forecast(cases, predicted)
    native(cases, actual)
    if predicted.read_bytes() != actual.read_bytes():
        raise RuntimeError("development score differs from prediction")
    print(f"Development parity on {len(cases) * len(ARMS) * len(MODELS)} attempts")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("dev").add_argument("save_to", type=Path, nargs="?")
    for mode in ("forecast", "native"):
        command = modes.add_parser(mode)
        command.add_argument("input", type=Path)
        command.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.mode == "dev":
        if args.save_to is not None:
            args.save_to.mkdir()
            develop(args.save_to)
        else:
            with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as directory:
                develop(Path(directory))
    elif args.mode == "forecast":
        forecast(load_cases(args.input), args.output)
    else:
        native(load_cases(args.input), args.output)


if __name__ == "__main__":
    main()
