from ex0.factory import AquaFactory, CreatureFactory, FlameFactory


def test_factory(factory: CreatureFactory) -> None:
    """Create, describe, and exercise both creatures from one factory."""
    base_creature = factory.create_base()
    evolved_creature = factory.create_evolved()
    print("Testing factory")
    print(base_creature.describe())
    print(base_creature.attack())
    print(evolved_creature.describe())
    print(evolved_creature.attack())
    print()


def battle(
    first_factory: CreatureFactory, second_factory: CreatureFactory
) -> None:
    """Make the base creatures from two factories fight."""
    first = first_factory.create_base()
    second = second_factory.create_base()
    print("Testing battle")
    print(first.describe())
    print(" vs.")
    print(second.describe())
    print(" fight!")
    print(first.attack())
    print(second.attack())


def main() -> None:
    """Demonstrate family factories and a base creature battle."""
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()
    test_factory(flame_factory)
    test_factory(aqua_factory)
    battle(flame_factory, aqua_factory)


if __name__ == "__main__":
    main()
