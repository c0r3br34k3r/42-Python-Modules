from typing import Callable

Spell = Callable[[str, int], str]
Condition = Callable[[str, int], bool]


def spell_combiner(
    spell1: Spell, spell2: Spell
) -> Callable[[str, int], tuple[str, str]]:
    """Return a spell that combines the results of two spells."""
    def combined(target: str, power: int) -> tuple[str, str]:
        return spell1(target, power), spell2(target, power)

    return combined


def power_amplifier(base_spell: Spell, multiplier: int) -> Spell:
    """Return a spell that multiplies power before casting."""
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(condition: Condition, spell: Spell) -> Spell:
    """Return a spell that casts only when its condition succeeds."""
    def conditional(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return conditional


def spell_sequence(spells: list[Spell]) -> Callable[[str, int], list[str]]:
    """Return a spell that casts every supplied spell in order."""
    def sequence(target: str, power: int) -> list[str]:
        return [spell(target, power) for spell in spells]

    return sequence


def main() -> None:
    """Demonstrate the four higher-order spell modifiers."""
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} with {power} power"

    def heal(target: str, power: int) -> str:
        return f"Heals {target} for {power} HP"

    def is_powerful(target: str, power: int) -> bool:
        return bool(target) and power >= 10

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(f"Combined spell result: {combined('Dragon', 10)}")
    print("\nTesting power amplifier...")
    amplified = power_amplifier(fireball, 3)
    print(f"Original: {fireball('Dragon', 10)}")
    print(f"Amplified: {amplified('Dragon', 10)}")
    print("\nTesting conditional caster...")
    conditional = conditional_caster(is_powerful, fireball)
    print(conditional("Dragon", 10))
    print(conditional("Dragon", 2))
    print("\nTesting spell sequence...")
    print(spell_sequence([fireball, heal])("Dragon", 10))
    print(f"Callable check: {callable(combined)}")


if __name__ == "__main__":
    main()
