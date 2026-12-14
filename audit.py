"""Validate the index and report coverage. Run with Python 3.9+."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check(condition, context):
    if not condition:
        raise ValueError(context)


index = read(root / "index.json")
expected = Counter((s["domain"], s["name"], s["requirements_count"])
                   for s in index["systems"])
actual = Counter()
counts = defaultdict(Counter)
sources = defaultdict(set)
for path in sorted(root.glob("*/*.json")):
    if path.parent.name == "protocol":
        continue
    data = read(path)
    meta = data["metadata"]
    domain = meta["domain_name"]
    name = data["system_name"]
    rows = data["oracle_requirements"]
    ids = {r["id"] for r in rows}
    check(len(ids) == len(rows) == meta["num_raw_requirements"], path)
    actual[domain, name, len(rows)] += 1
    raw = re.findall(r"^(REQ-\d+): (.*)$", data["raw_text"], re.M)
    check(Counter(i for i, _ in raw) == Counter(sorted(ids)), path)
    descriptions = {r["id"]: r["description"] for r in rows}
    stats = counts[domain]
    stats.update(systems=1, requirements=len(rows),
                 links=len(data["traceability_links"]),
                 annotations=len(data["ambiguity_annotations"]))
    for row in rows:
        check(set(row["dependencies"]) <= ids, (path, row["id"]))
        sources[row["description"]].add(name)
    for key, target in data["traceability_links"].items():
        matches = [i for i, text in descriptions.items() if text[:80] == key]
        check(matches and re.fullmatch(r"paragraph_\d+", target), (path, key))
        stats["shared_keys"] += int(len(matches) > 1)
    for ann in data["ambiguity_annotations"]:
        i = ann["requirement_id"]
        check(i in ids and 0 <= ann["ambiguity_score"] <= 1, (path, i))
        stats["absent_terms"] += sum(term.casefold() not in dict(raw)[i].casefold()
                                     for term in ann["vague_terms"])
    stats["exact_raw"] += sum(descriptions[i] == text for i, text in raw)

check(actual == expected and set(counts) == set(index["domains"]), "index mismatch")
total = sum(counts.values(), Counter())
for field in ("systems", "requirements"):
    check(total[field] == index["total_" + field], field)
for domain, stats in list(counts.items()) + [("Total", total)]:
    print(domain, dict(stats))
print("Distinct descriptions shared across systems:", sum(len(v) > 1 for v in sources.values()))
