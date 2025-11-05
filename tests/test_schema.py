from pathlib import Path

import yaml

from vpt.schema import ValidationPlan


def test_example_yaml_validates() -> None:
    p = Path(__file__).resolve().parents[1] / "examples" / "battery_dock.yaml"
    raw = yaml.safe_load(p.read_text())
    plan = ValidationPlan.parse_obj(raw)
    assert plan.title.lower().startswith("battery dock")
    assert plan.ids.prefix == "EV_2025"
    assert len(plan.steps) >= 5

