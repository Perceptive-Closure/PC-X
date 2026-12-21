"""Optional local integrity and review ledger for the PC-X four-gap campaign.

Python 3.10+. This utility never calls agents or evaluates mathematical truth.
Use a separate work folder. Run 'python review_ledger.py --help' for usage.
"""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ROLES = ('PROVE', 'ATTACK', 'VERIFY', 'PRIOR')
FIELDS = ('claim', 'version', 'role', 'statement_sha256', 'agent_id',
          'status', 'initial_exposure', 'evidence', 'notes')
TOKEN = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]*\Z')


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def local_path(root, name):
    if not name or Path(name).is_absolute():
        raise ValueError(f"Expected a relative file path, received {name!r}")
    path = (root / name).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f"Path escapes working folder: {name!r}")
    return path


def check_kit():
    records = (ROOT / 'SHA256SUMS.txt').read_text('utf-8').splitlines()
    seen = set()
    for line in records:
        h, sep, rel = line.partition('  ')
        if not sep or not re.fullmatch('[0-9a-f]{64}', h) or rel in seen:
            raise ValueError(f"Bad or duplicate manifest entry: {line!r}")
        seen.add(rel)
        if digest(local_path(ROOT, rel)) != h:
            raise ValueError(f"Digest mismatch: {rel}")
    if not seen:
        raise ValueError("Empty kit manifest")
    print(f"Verified {len(seen)} listed files. Extra files are ignored.")


def statements(work):
    found = {}
    base = work / 'claims'
    for p in sorted(base.rglob('statement.md')):
        parts = p.relative_to(base).parts
        if len(parts) != 3 or not all(TOKEN.fullmatch(s) for s in parts[:2]):
            raise ValueError(f"Use claims/ID/VERSION/statement.md: {p}")
        if not p.resolve().is_relative_to(work) or not p.read_text('utf-8').strip():
            raise ValueError(f"Missing usable local statement: {p}")
        found[parts[:2]] = digest(p)
    if not found:
        raise ValueError("No statements. Create claims/ID/VERSION/statement.md in the work folder first.")
    return found


def records(ledger):
    if not ledger.exists():
        return []
    with ledger.open('r', encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != list(FIELDS):
            raise ValueError(f"Unexpected header in {ledger}. Use a dedicated review ledger.")
        rows = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError('Malformed review row')
    return rows


def run_reviews(work, sync):
    work = work.resolve()
    if work == ROOT or work.is_relative_to(ROOT / 'evidence'):
        raise ValueError("Choose a work directory separate from the kit and its evidence.")
    claims = statements(work)
    ledger = work / 'REVIEW-JOBS.csv'
    if ledger.is_symlink():
        raise ValueError("Do not use a symlink for the review ledger.")
    jobs = {}
    for r in records(ledger):
        k = (r['claim'], r['version'], r['role'])
        if k in jobs or k[:2] not in claims or k[2] not in ROLES:
            raise ValueError(f"Unknown or duplicate row {k}")
        if claims[k[:2]] != r['statement_sha256']:
            raise ValueError(f"Statement changed for {k[:2]}. Restore it and use a new version for edits.")
        jobs[k] = r
    missing = [key+(role,) for key in claims for role in ROLES if key+(role,) not in jobs]
    if sync:
        if missing:
            linebreak = ledger.exists() and ledger.stat().st_size and not ledger.read_bytes().endswith((b'\n', b'\r'))
            with ledger.open('a', encoding='utf-8', newline='') as f:
                if linebreak:
                    f.write('\n')
                writer = csv.writer(f)
                if not jobs:
                    writer.writerow(FIELDS)
                for cid, ver, role in missing:
                    writer.writerow([cid, ver, role, claims[cid,ver], '', 'queued', '', '', ''])
        print(f"Recorded {len(claims)} statement versions. Added {len(missing)} review slots. No agents dispatched.")
        return
    errors = []
    for k in missing:
        errors.append(f"Missing role: {k}")
    seen_files = {}
    for cid, ver in claims:
        used = {}
        for role in ROLES:
            k = (cid, ver, role)
            if k not in jobs:
                continue
            row = jobs[k]
            if row['status'].strip().lower() != 'done':
                errors.append(f"{k}: {row['status'] or 'missing status'}")
            who = row['agent_id'].strip().casefold()
            if not who or who in {'unknown', 'none', 'tbd', 'pending', '-', 'parent', '/root'}:
                errors.append(f"{k}: missing independent agent ID")
            elif who in used:
                errors.append(f"{k}: shares agent with {used[who]}")
            else:
                used[who] = role
            exposure = row['initial_exposure'].strip()
            if not exposure:
                errors.append(f"{k}: record what the agent saw")
            if role == 'ATTACK' and exposure != 'statement-only':
                errors.append(f"{k}: first attack not recorded as statement-only")
            try:
                p = local_path(work, row['evidence'].strip())
            except ValueError as e:
                errors.append(f"{k}: {e}")
                continue
            if not p.is_file() or p.stat().st_size == 0 or p.name == 'statement.md':
                errors.append(f"{k}: no separate nonempty report at {p}")
                continue
            signature = digest(p)
            if signature in seen_files:
                errors.append(f"{k}: duplicate report content with {seen_files[signature]}")
            seen_files[signature] = k
    print(f"{len(claims)} statement versions, {len(jobs)} role rows, {len(errors)} review exceptions.")
    for e in errors:
        print(e)
    print("This checks the ledger only. Verify agent history, actual exposure, proofs, citations and verdicts separately.")
    if errors:
        raise SystemExit(1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('check-kit', help="Check the included file hashes.")
    for op, desc in [('sync', 'Register statement versions and append missing reviewer slots.'),
                     ('audit', 'Report missing or reused reviewers, changed texts and missing evidence.')]:
        p = sub.add_parser(op, help=desc)
        p.add_argument('work', type=Path, help='Folder containing claims/ID/VERSION/statement.md files')
    args = parser.parse_args()
    if args.action == 'check-kit':
        check_kit()
    else:
        run_reviews(args.work, args.action == 'sync')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, csv.Error) as e:
        print(str(e), file=sys.stderr)
        raise SystemExit(2)

