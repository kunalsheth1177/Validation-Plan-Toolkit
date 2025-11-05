from pathlib import Path

import yaml

from vpt.evidence import generate_evidence_items
from vpt.render import render_markdown
from vpt.schema import ValidationPlan


def test_render_contains_sections() -> None:
    root = Path(__file__).resolve().parents[1]
    raw = yaml.safe_load((root / "examples" / "battery_dock.yaml").read_text())
    plan = ValidationPlan.parse_obj(raw)
    evidence_items = generate_evidence_items(plan)
    md = render_markdown(plan, evidence_items, templates_dir=root / "vpt" / "templates")
    assert "## Preconditions" in md
    assert "## Procedure" in md
    assert "## Oracles" in md
    assert "## Pass/Fail Criteria" in md
    assert "## Hazards & Mitigations" in md
    assert "## Evidence Checklist" in md
    assert "## Owners" in md
    assert "## Links" in md

