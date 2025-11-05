
from __future__ import annotations

from pathlib import Path
from typing import Iterable

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .schema import EvidenceItem, ValidationPlan


def _get_env(templates_dir: Path) -> Environment:
    return Environment(
        loader=FileSystemLoader(str(templates_dir)),
        autoescape=select_autoescape(disabled_extensions=(".md", ".j2")),
        trim_blocks=True,
        lstrip_blocks=True,
    )


def render_markdown(
    plan: ValidationPlan,
    evidence_items: Iterable[EvidenceItem],
    templates_dir: Path,
) -> str:
    env = _get_env(templates_dir)
    template = env.get_template("plan.md.j2")
    return template.render(plan=plan, evidence_items=list(evidence_items))

