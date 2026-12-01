"""The staged population wallet must be readable by the real runner loader."""

import json
from pathlib import Path

from robots.playing import load_seed_zeny


def test_staged_population_zeny_seed_matches_resolved_roster() -> None:
    root = Path(__file__).resolve().parents[1]
    seed = load_seed_zeny(root / "run/worlds/population-live/seed-zeny.json")
    population = json.loads((root / "run/worlds/population-live/population.json").read_text())
    assert seed is not None
    assert set(seed) == {persona["persona_id"] for persona in population["personas"]}
    assert all(balance >= 0 for balance in seed.values())
