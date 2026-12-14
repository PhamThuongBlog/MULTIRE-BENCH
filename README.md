# MULTIRE-BENCH

An English benchmark for studying how language models and multi-agent systems extract, normalize and trace software requirements. Each project pairs a requirements document with reference records. The documents already contain numbered requirements. This release is suitable for studying normalization and evidence alignment, with limited evidence about elicitation from unstructured interviews.

## Quick start

Use Python 3.9+ with the standard library. Run from the repository root.

```bash
git clone https://github.com/PhamThuongBlog/MULTIRE-BENCH.git
cd MULTIRE-BENCH
git rev-parse HEAD
python audit.py
```


Load one system and separate model input from evaluation data.

```python
import json
from pathlib import Path

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

manifest = load("protocol/manifest.json")
sid = "healthcare/ehr_patient_portal"
doc = load(sid + ".json")
model_input = doc["raw_text"]
print(model_input[:300])

# Evaluation only, after saving model predictions
gold = {r["id"]: r for r in doc["oracle_requirements"]}
anchors = manifest[sid]["requirements"]
for rid, ref in gold.items():
    start, end = anchors[rid]["span"]
    assert model_input[start:end].startswith(rid + ":")
print(len(gold), "reference requirements")
```

## Dataset card

Counts from [index.json](index.json) and the project files at source revision `33e1517`. Links count stored dictionary entries. Annotations count records.

| Domain | Systems | Requirements | Legacy links | Ambiguity annotations |
|---|---:|---:|---:|---:|
| Healthcare | 5 | 196 | 87 | 110 |
| Finance | 5 | 216 | 75 | 92 |
| Safety-Critical IoT | 5 | 203 | 109 | 0 |
| Enterprise | 5 | 207 | 91 | 135 |
| Total | 20 | 822 | 362 | 337 |

- Use the relative path without extension as the system ID. Join on **(system ID, requirement ID)**. IDs restart per system. Use the manifest paths because the IoT folder and domain code differ.
- Each UTF-8 JSON contains `raw_text`, `system_name`, `domain`, `metadata`, `stakeholder_count`, `regulatory`, `nfr_density` and a system-level `ambiguity_score`. All files record `generated_seed: 42`. Source histories, generation procedures and independent expert validation are undocumented.
- `oracle_requirements` contains `id`, `description`, `stakeholders`, `priority`, `rationale`, `dependencies` and `acceptance_criteria`. Some fields go beyond evidence in the source line. Avoid treating every added detail as recoverable from the input.
- `ambiguity_annotations` contains `requirement_id`, `ambiguity_score` and `vague_terms`. Empty term lists occur. Missing annotations indicate unknown label status. Exclude IoT from annotated-only averages.
- [Manifest](protocol/manifest.json) adds roles, context, missing fields and 822 ID-based spans. Each span is a zero-based, end-exclusive Python character slice of decoded raw_text including the ID. These are mechanical alignments. They establish location only. JSON null means unavailable or unverified.
- `traceability_links` maps 80-character description prefixes to paragraph labels. **199 of 362 keys match multiple references within the same system.** The manifest infers a candidate by matching both prefix and paragraph number (numeric ID plus 2 in Enterprise, plus 3 elsewhere). This empirical rule fits all entries. Preserve the original labels and verify the convention before scoring historical predictions. Never count 822 derived spans as 822 original links.

## Running an experiment
1. Pin the Git commit. The original replication plan specified GPT-4-turbo, but that model was unavailable to the account used for the rerun. The completed live rerun used GPT-4o instead. Original framework prompts and configurations are unavailable; therefore, B2–B4 below are local adaptations, not faithful replications of MARE, iReDev or RADIANT.
2. For **new cross-domain experiments**, select one zero-based fold in [proposed_folds.json](protocol/proposed_folds.json). Each holds out one test domain and one validation domain, leaving two training domains (10/5/5 systems). Repeat across four folds. All labels are public. These splits were added after the reported experiments. There are 147 distinct descriptions repeated across systems, with zero exact description overlap between partitions within each proposed fold. Check near duplicates separately.
3. Pass only raw_text to the model. For example, ask “Return a JSON array with source ID, normalized requirement and verbatim evidence for each requirement. Use null for unsupported fields.” Freeze prompts and matching rules before testing. Keep reference data out of retrieval indexes and agent memory.
4. Save predictions and a copy of [run.template.json](protocol/run.template.json) per system and trial. Record exact model and prompt versions, tool settings, decoding, retries, usage, cost, latency and scorer configuration. Remove credentials and personal information.
5. Suggested diagnostics for new studies: report ID coverage as distinct valid predicted IDs divided by reference IDs. Separately measure normalized text exact match over all references (one prediction per ID, missing or duplicate IDs score zero). Report evidence accuracy as the fraction of references with a correctly located source line. IDs are visible, so include a copy baseline. For semantic alignment specify encoder, similarity, assignment and threshold. Report system means and domain breakdowns. These diagnostics do not reproduce the paper's SA, Coverage or Traceability scores.

For ambiguity studies, 485 source statements exactly equal their references after stripping the ID. The other 337 correspond exactly to annotated IDs. Comparing source and reference would leak the target. Report annotation recovery separately from human judgments of ambiguity.

## Replication results (2026-12-14)

The completed live rerun used API model `gpt-4o` (returned model ID `gpt-4o-2024-08-06`), Python 3.13.6, temperature 0, `max_tokens=16384`, no retries and no seed. All 80 system-method records completed successfully across 340 API calls (`finish_reason=stop`). Metrics are means over 20 systems per method.

| Method | Configuration in this rerun | SA | Coverage | TR_id | API calls | Total tokens |
|---|---|---:|---:|---:|---:|---:|
| B1 – Zero-Shot | Single-stage pipeline | 0.561187 | 0.989835 | 1.000 | 20 | 118,542 |
| B2 – MARE adaptation | Five-stage pipeline | 0.564940 | 0.998276 | 1.000 | 100 | 971,338 |
| B3 – iReDev adaptation | Six-stage blackboard | 0.575009 | 0.991764 | 1.000 | 120 | 1,865,539 |
| B4 – RADIANT adaptation | Five-stage task decomposition | 0.573909 | 0.991764 | 1.000 | 100 | 979,260 |

B2–B4 use locally adapted topologies and prompts in the runner; they do not reproduce the original frameworks because their original prompts and configurations are unavailable. These are GPT-4o results, not GPT-4-turbo results. `TR_id` checks whether IDs appear in generated artifacts; it does not validate source evidence. This is a single run, so it does not establish statistical significance. The runner did not record USD cost.

Reproducibility artifacts:

- [Full-precision summary](replication/gpt-4o-2026-12-14/summary.json)
- [Per-system records, metrics and predictions](replication/gpt-4o-2026-12-14/run_records.jsonl)
- [Environment and source hashes](replication/gpt-4o-2026-12-14/environment.json)
- [Runner snapshot](replication/gpt-4o-2026-12-14/run.py)
- [Supporting `paper1` source package](replication/gpt-4o-2026-12-14/paper1/)
- [Dependencies](replication/gpt-4o-2026-12-14/requirements.txt)

## Verification and reuse

Run `python build.py` to regenerate the manifest and folds, then `python audit.py` and `git diff -- protocol`.

