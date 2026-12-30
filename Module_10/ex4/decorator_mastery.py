import functools
import time
from collections.abc import Callable
from typing import ParamSpec, TypeVar, cast

P = ParamSpec("P")
R = TypeVar("R")


def spell_timer(func: Callable[P, R]) -> Callable[P, R]:
    """Print a function name and execution duration around a call."""
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"Casting {func.__name__}...")
        started_at = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - started_at
            print(f"Spell completed in {elapsed:.3f} seconds")

    return wrapper


def power_validator(
    min_power: int,
) -> Callable[[Callable[P, str]], Callable[P, str]]:
    """Create a decorator that rejects calls below a power threshold."""
    def decorate(func: Callable[P, str]) -> Callable[P, str]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> str:
            keyword_args = cast(dict[str, object], kwargs)
            candidate: object | None = keyword_args.get("power")
            positional_args = cast(tuple[object, ...], args)
            if candidate is None and positional_args:
                candidate = positional_args[-1]
            if not isinstance(candidate, int) or candidate < min_power:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)

        return wrapper

    return decorate


def retry_spell(
    max_attempts: int,
) -> Callable[[Callable[P, R]], Callable[P, R | str]]:
    """Create a decorator that retries a failing spell up to its limit."""
    def decorate(func: Callable[P, R]) -> Callable[P, R | str]:
        @functools.wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R | str:
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt < max_attempts:
                        print(
                            "Spell failed, retrying... "
                            f"(attempt {attempt}/{max_attempts})"
                        )
            return (
                "Spell casting failed after "
                f"{max_attempts} attempts"
            )

        return wrapper

    return decorate


@power_validator(10)
def cast_standalone(spell_name: str, power: int) -> str:
    """Return the result of a spell with sufficient power."""
    return f"Successfully cast {spell_name} with {power} power"


class MageGuild:
    """Demonstrate static validation and a protected spell method."""

    @staticmethod
    def validate_mage_name(name: str) -> bool:
        """Return whether a name is at least three letters or spaces."""
        return len(name) >= 3 and all(
            character.isalpha() or character == " " for character in name
        )

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        """Cast a spell when the power reaches the guild minimum."""
        return f"Successfully cast {spell_name} with {power} power"


def main() -> None:
    """Demonstrate timer, retry, validation, and static method behavior."""
    @spell_timer
    def cast_fireball() -> str:
        return "Fireball cast!"

    attempts = 0

    @retry_spell(3)
    def unstable_spell() -> str:
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise ValueError("Temporary spell failure")
        return "Waaaaaaagh spelled !"

    print("Testing spell timer...")
    print(f"Result: {cast_fireball()}")
    print("\nTesting retrying spell...")
    print(unstable_spell())
    guild = MageGuild()
    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Merlin"))
    print(MageGuild.validate_mage_name("M3rlin"))
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Lightning", 5))
    print(cast_standalone("Spark", 15))


if __name__ == "__main__":
    main()
