
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

from .schema import EvidenceIndex, EvidenceItem, ValidationPlan


@dataclass
class EvidenceConfig:
    categories: List[str]


DEFAULT_EVIDENCE_CONFIG = EvidenceConfig(categories=["logs", "photos", "waveforms"])


def _format_id(prefix: str, index: int) -> str:
    return f"{prefix}_{index:04d}"


def generate_evidence_items(plan: ValidationPlan) -> List[EvidenceItem]:
    items: List[EvidenceItem] = []
    # Generate one evidence item per step, labeled with the step description
    for idx, step in enumerate(plan.steps, start=1):
        items.append(EvidenceItem(id=_format_id(plan.ids.prefix, idx), label=step))
    return items


def create_evidence_directories(
    base_dir: Path,
    items: Iterable[EvidenceItem],
    config: EvidenceConfig = DEFAULT_EVIDENCE_CONFIG,
) -> None:
    base_dir.mkdir(parents=True, exist_ok=True)
    for ev in items:
        ev_dir = base_dir / ev.id
        for cat in config.categories:
            (ev_dir / cat).mkdir(parents=True, exist_ok=True)


def write_evidence_index(base_dir: Path, prefix: str, items: Iterable[EvidenceItem]) -> Path:
    index = EvidenceIndex(prefix=prefix, items=list(items))
    index_path = base_dir / "evidence_index.json"
    index_path.write_text(json.dumps(index.dict(), indent=2))
    return index_path

