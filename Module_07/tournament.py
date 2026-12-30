from ex0.factory import AquaFactory, CreatureFactory, FlameFactory
from ex1.factory import HealingCreatureFactory, TransformCreatureFactory
from ex2.strategy import (
    AggressiveStrategy,
    BattleStrategy,
    DefensiveStrategy,
    InvalidStrategyError,
    NormalStrategy,
)


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    """Make each opponent fight each later opponent once."""
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        for first_index in range(len(opponents)):
            first_factory, first_strategy = opponents[first_index]
            first_creature = first_factory.create_base()
            for second_index in range(first_index + 1, len(opponents)):
                second_factory, second_strategy = opponents[second_index]
                second_creature = second_factory.create_base()
                print("\n* Battle *")
                print(first_creature.describe())
                print(" vs.")
                print(second_creature.describe())
                print(" now fight!")
                for action in first_strategy.act(first_creature):
                    print(action)
                for action in second_strategy.act(second_creature):
                    print(action)
    except InvalidStrategyError as error:
        print(f"Battle error, aborting tournament: {error}")


def main() -> None:
    """Demonstrate supported and unsupported tournament strategies."""
    flame = FlameFactory()
    aqua = AquaFactory()
    healing = HealingCreatureFactory()
    transforming = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()
    defensive = DefensiveStrategy()
    tournaments: list[
        tuple[str, list[tuple[CreatureFactory, BattleStrategy]]]
    ] = [
        ("Tournament 0 (basic)", [(flame, normal), (healing, defensive)]),
        ("Tournament 1 (error)", [(flame, aggressive), (healing, defensive)]),
        (
            "Tournament 2 (multiple)",
            [(aqua, normal), (healing, defensive), (transforming, aggressive)],
        ),
    ]
    for label, opponents in tournaments:
        print(f"\n{label}")
        battle(opponents)


if __name__ == "__main__":
    main()
