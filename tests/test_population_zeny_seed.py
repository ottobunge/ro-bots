"""The staged population wallet must be readable by the real runner loader."""

import json
from pathlib import Path

import pytest

from robots.playing import load_seed_zeny


def test_staged_population_zeny_seed_matches_resolved_roster() -> None:
    root = Path(__file__).resolve().parents[1]
    path = root / "run/worlds/population-live/seed-zeny.json"
    seed = load_seed_zeny(path)
    population = json.loads((root / "run/worlds/population-live/population.json").read_text())
    roster = {persona["persona_id"] for persona in population["personas"]}
    assert seed is not None
    assert set(seed) == roster
    assert set(json.loads(path.read_text())) == roster  # The writer's canonical format is flat.
    assert all(balance >= 0 for balance in seed.values())


@pytest.mark.parametrize(
    ("body", "expected"),
    [
        ({"person": 3}, {"person": 3}),
        ({"fleet_total": 3, "leg": 143, "zeny": {"person": 3}}, {"person": 3}),
    ],
)
def test_loader_accepts_flat_and_legacy_wrapped_seed(
    tmp_path: Path, body: dict[str, object], expected: dict[str, int]
) -> None:
    path = tmp_path / "seed.json"
    path.write_text(json.dumps(body))
    assert load_seed_zeny(path) == expected


@pytest.mark.parametrize(
    "body",
    [
        {"fleet_total": 4, "leg": 143, "zeny": {"person": 3}},
        {"fleet_total": 3, "leg": 143, "zeny": {"person": 3}, "extra": 1},
        {"fleet_total": 3, "leg": 143, "zeny": [3]},
    ],
)
def test_loader_rejects_invalid_wrapped_seed(tmp_path: Path, body: dict[str, object]) -> None:
    path = tmp_path / "seed.json"
    path.write_text(json.dumps(body))
    with pytest.raises((TypeError, ValueError)):
        load_seed_zeny(path)
