# Validation Plan Toolkit (VPT)

Generate audit-friendly Markdown validation plans from YAML, with auto-generated evidence IDs and folder scaffolding.

## Install

```bash
pip install -e .[dev]
```

## One-command demo

```bash
make demo
```

This installs deps, lints, type-checks, runs tests, and generates the example plan and evidence. Open `artifacts/battery_dock.md` in VS Code Markdown preview.

## CLI

```bash
vpt generate \
  --in examples/battery_dock.yaml \
  --out artifacts/battery_dock.md \
  --evidence-dir artifacts/EV_2025_0001
```

## Example run

Run end-to-end locally:

```bash
python -m vpt.cli generate \
  --in examples/battery_dock.yaml \
  --out artifacts/battery_dock.md \
  --evidence-dir artifacts/EV_2025_0001
```

Example console output:

```text
Validation plan generated:
  Plan: artifacts/battery_dock.md
  Evidence root: artifacts/EV_2025_0001
  Evidence index: artifacts/EV_2025_0001/evidence_index.json
  Items: 6
```

Markdown preview (head):

```markdown
# Battery Dock Validation Plan

## Preconditions
- DUT firmware v1.4.2 installed
- Lab ambient temperature 20-25 C
- Calibrated multimeter available

## Procedure
1. Inspect dock connectors for debris and damage
1. Verify dock detects battery insertion within 2 seconds
1. Measure charge current at 1C ±5%
1. Validate thermal throttling engages above 45 C
1. Ensure LED indicators reflect charging states (idle, charging, fault)
1. Power cycle dock and confirm state recovery

## Evidence Checklist
- [ ] EV_2025_0001 — Inspect dock connectors for debris and damage
- [ ] EV_2025_0002 — Verify dock detects battery insertion within 2 seconds
```

Evidence index (truncated):

```json
{
  "prefix": "EV_2025",
  "items": [
    { "id": "EV_2025_0001", "label": "Inspect dock connectors for debris and damage" },
    { "id": "EV_2025_0002", "label": "Verify dock detects battery insertion within 2 seconds" }
  ]
}
```

Evidence directory tree (first levels):

```text
artifacts/EV_2025_0001
artifacts/EV_2025_0001/EV_2025_0001
artifacts/EV_2025_0001/EV_2025_0001/logs
artifacts/EV_2025_0001/EV_2025_0001/photos
artifacts/EV_2025_0001/EV_2025_0001/waveforms
...
```

## Development

- Lint: `ruff check .`
- Types: `mypy .`
- Test: `pytest -q`

## Schema Overview

- Title
- Preconditions
- Steps
- Oracles
- Pass/Fail Criteria
- Hazards & Mitigations
- Owners
- Links
- IDs: `prefix` (e.g., `EV_2025`)

Evidence IDs are generated sequentially from the `ids.prefix` and listed in the Evidence Checklist.

