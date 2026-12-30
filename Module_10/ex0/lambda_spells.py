from typing import TypedDict


class Artifact(TypedDict):
    name: str
    power: int
    type: str


class Mage(TypedDict):
    name: str
    power: int
    element: str


def artifact_sorter(artifacts: list[Artifact]) -> list[Artifact]:
    """Return artifacts sorted by descending power."""
    return sorted(
        artifacts, key=lambda artifact: artifact["power"], reverse=True
    )


def power_filter(mages: list[Mage], min_power: int) -> list[Mage]:
    """Return mages whose power reaches the requested minimum."""
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    """Add the required marker around every spell name."""
    return list(map(lambda spell: f"* {spell} *", spells))


def mage_stats(mages: list[Mage]) -> dict[str, int | float]:
    """Return maximum, minimum, and average mage power."""
    if not mages:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    powers = list(map(lambda mage: mage["power"], mages))
    return {
        "max_power": max(powers, key=lambda power: power),
        "min_power": min(powers, key=lambda power: power),
        "avg_power": round(sum(powers) / len(powers), 2),
    }


def main() -> None:
    """Demonstrate sorting, filtering, mapping, and mage statistics."""
    artifacts: list[Artifact] = [
        {"name": "Crystal Orb", "power": 85, "type": "focus"},
        {"name": "Fire Staff", "power": 92, "type": "staff"},
    ]
    mages: list[Mage] = [
        {"name": "Ari", "power": 70, "element": "fire"},
        {"name": "Bela", "power": 90, "element": "water"},
    ]
    print("Testing artifact sorter...")
    for artifact in artifact_sorter(artifacts):
        print(f"{artifact['name']} ({artifact['power']} power)")
    print("\nTesting power filter...")
    print(power_filter(mages, 80))
    print("\nTesting spell transformer...")
    print(" ".join(spell_transformer(["fireball", "heal", "shield"])))
    print(f"\nMage stats: {mage_stats(mages)}")


if __name__ == "__main__":
    main()
