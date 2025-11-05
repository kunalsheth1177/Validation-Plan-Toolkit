from pathlib import Path

import yaml

from vpt.evidence import (
    create_evidence_directories,
    generate_evidence_items,
    write_evidence_index,
)
from vpt.schema import ValidationPlan


def test_evidence_structure_tmp(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[1]
    raw = yaml.safe_load((root / "examples" / "battery_dock.yaml").read_text())
    plan = ValidationPlan.parse_obj(raw)
    items = generate_evidence_items(plan)

    evidence_root = tmp_path / "EV_2025_0001"
    create_evidence_directories(evidence_root, items)
    index_path = write_evidence_index(evidence_root, plan.ids.prefix, items)

    # root exists and index written
    assert evidence_root.exists()
    assert index_path.exists()

    # first evidence id directory with categories
    first = evidence_root / items[0].id
    assert (first / "logs").exists()
    assert (first / "photos").exists()
    assert (first / "waveforms").exists()

