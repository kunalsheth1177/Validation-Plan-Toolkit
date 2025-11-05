.PHONY: demo setup lint type test generate

demo: setup lint type test generate
	@echo "\nDemo complete. Open artifacts/battery_dock.md in VS Code preview."

setup:
	python3 -m pip install --upgrade pip
	python3 -m pip install -e .[dev]

lint:
	python3 -m ruff check .

type:
	python3 -m mypy .

test:
	python3 -m pytest -q

generate:
	python3 -m vpt.cli generate \
	  --in examples/battery_dock.yaml \
	  --out artifacts/battery_dock.md \
	  --evidence-dir artifacts/EV_2025_0001

