.PHONY: audit test help

help:
	@echo "Vercel Node Guardian: Self-Driving Infrastructure PoC"
	@echo ""
	@echo "Usage:"
	@echo "  make audit    Run the autonomous node health audit (simulation)"
	@echo "  make test     Run unit tests for the guardian logic"

audit:
	@echo "[START] Starting Node Guardian Simulation..."
	@python3 agent/node_guardian.py

test:
	@echo "[SETUP] Running logic verification..."
	@python3 -m unittest tests/test_guardian.py
