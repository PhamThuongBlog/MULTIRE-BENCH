"""Generate a companion manifest without modifying the source documents."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent
out = root / "protocol"
systems = {}
for path in sorted(root.glob("*/*.json")):
    if path.parent == out:
        continue
    data = json.loads(path.read_text(encoding="utf-8"))
    sid = path.relative_to(root).with_suffix("").as_posix()
    raw = data["raw_text"]
    lines = {m[1]: m for m in re.finditer(r"^(REQ-\d+): (.*)$", raw, re.M)}
    rows = data["oracle_requirements"]
    roles = sorted({role for r in rows for role in r["stakeholders"]})
    annotations = {a["requirement_id"] for a in data["ambiguity_annotations"]}
    links = data["traceability_links"]
    offset = 2 if data["domain"] == "enterprise" else 3
    anchors = {}
    for row in rows:
        rid = row["id"]
        m = lines[rid]
        key = row["description"][:80]
        target = "paragraph_" + str(int(rid[4:]) + offset)
        if (m[2] != row["description"]) != (rid in annotations):
            raise ValueError((sid, rid, "annotation pattern changed"))
        anchors[rid] = dict(span=list(m.span()), annotated=rid in annotations,
                            inferred_legacy_target=target if links.get(key) == target else None,
                            requirement_type=None, constraints=None,
                            adjudication=None, unsupported=None)
    if sorted(a["inferred_legacy_target"] for a in anchors.values()
              if a["inferred_legacy_target"]) != sorted(links.values()):
        raise ValueError((sid, "legacy mapping changed"))
    systems[sid] = dict(domain=data["metadata"]["domain_name"], language="en",
                        roles=roles, regulatory=data["regulatory"], architecture=None,
                        complexity=None, source=None, license=None, expert_review=None,
                        ambiguity_5pt=round(data["ambiguity_score"]*5, 2) if annotations else None,
                        requirements=anchors)

domains = sorted({s["domain"] for s in systems.values()})
folds = []
for i, test in enumerate(domains):
    dev = domains[(i+1) % len(domains)]
    groups = {"train": [], "validation": [], "test": []}
    for sid, s in systems.items():
        groups[{test: "test", dev: "validation"}.get(s["domain"], "train")].append(sid)
    folds.append(groups)
for name, value in [("manifest", systems), ("proposed_folds", folds)]:
    (out / (name + ".json")).write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
