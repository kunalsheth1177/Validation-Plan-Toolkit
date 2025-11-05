from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any, Dict, cast

import yaml

from .evidence import (
    create_evidence_directories,
    generate_evidence_items,
    write_evidence_index,
)
from .render import render_markdown
from .schema import ValidationPlan


def _load_yaml(path: Path) -> Dict[str, Any]:
    data: Any = yaml.safe_load(path.read_text())
    if not isinstance(data, dict):
        raise TypeError("Input YAML must parse to a mapping at top level")
    # narrow type for downstream consumers
    return cast(Dict[str, Any], data)


def cmd_generate(args: argparse.Namespace) -> int:
    in_path = Path(args.in_path)
    out_path = Path(args.out_path)
    evidence_dir = Path(args.evidence_dir)

    raw = _load_yaml(in_path)
    plan = ValidationPlan.parse_obj(raw)

    # Evidence items derived from steps, IDs based on plan.ids.prefix
    evidence_items = generate_evidence_items(plan)
    create_evidence_directories(evidence_dir, evidence_items)
    index_path = write_evidence_index(evidence_dir, plan.ids.prefix, evidence_items)

    # Render markdown
    templates_dir = Path(__file__).parent / "templates"
    markdown = render_markdown(plan, evidence_items, templates_dir)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(markdown)

    print("Validation plan generated:")
    print(f"  Plan: {out_path}")
    print(f"  Evidence root: {evidence_dir}")
    print(f"  Evidence index: {index_path}")
    print(f"  Items: {len(evidence_items)}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="vpt", description="Validation Plan Toolkit")
    sub = p.add_subparsers(dest="command", required=True)

    g = sub.add_parser("generate", help="Generate Markdown plan and evidence skeleton")
    g.add_argument("--in", dest="in_path", required=True, help="Input YAML path")
    g.add_argument("--out", dest="out_path", required=True, help="Output Markdown path")
    g.add_argument(
        "--evidence-dir",
        dest="evidence_dir",
        required=True,
        help="Evidence root dir",
    )
    g.set_defaults(func=cmd_generate)

    return p


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    parser = build_parser()
    ns = parser.parse_args(argv)
    result: int = ns.func(ns)
    return result


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())

