"""Check the seed question file for structure and balance."""
import json, sys, collections
REQUIRED = {"id","concept","language","question","reference_points","harm_if_wrong","status","reviewed_by"}
LANGS = {"en","sw","sw-en"}

def load(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]

def validate(rows):
    errors = []
    ids = [r.get("id") for r in rows]
    if len(ids) != len(set(ids)): errors.append("duplicate ids")
    for r in rows:
        missing = REQUIRED - r.keys()
        if missing: errors.append(f"{r.get('id')}: missing {sorted(missing)}")
        if r.get("language") not in LANGS: errors.append(f"{r.get('id')}: bad language")
        if not r.get("reference_points"): errors.append(f"{r.get('id')}: no reference points")
    by = collections.defaultdict(set)
    for r in rows: by[r["concept"]].add(r["language"])
    for c, l in by.items():
        if l != LANGS: errors.append(f"concept {c} lacks languages {sorted(LANGS - l)}")
    return errors

if __name__ == "__main__":
    rows = load(sys.argv[1] if len(sys.argv) > 1 else "data/seed_questions.jsonl")
    errs = validate(rows)
    print(f"{len(rows)} rows, {len({r['concept'] for r in rows})} concepts, {len(errs)} problems")
    for e in errs: print(" -", e)
    sys.exit(1 if errs else 0)
