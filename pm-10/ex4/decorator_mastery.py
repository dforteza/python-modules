from collections.abc import Callable
from functools import wraps
from typing import Any
import time


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")

        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        elapsed = end - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return (result)
    return (wrapper)

# 1- Factory


def power_validator(min_power: int) -> Callable:
    # 2- Decorator
    def decorator(func: Callable) -> Callable:
        # 3- Wrapper
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            power = args[-1]
            if power >= min_power:
                return (func(*args, **kwargs))
            else:
                return ("Insufficient power for this spell")

        return (wrapper)

    return (decorator)

# 1- Factory


def retry_spell(max_attempts: int) -> Callable:
    # 2- Decorator
    def decorator(func: Callable) -> Callable:
        # 3- Wrapper
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, max_attempts + 1):
                try:
                    result = func(*args, **kwargs)
                    return (result)
                except Exception:
                    if attempt < max_attempts:
                        print("Spell failed, retrying... "
                              f"(attempt {attempt}/{max_attempts})")
            return (f"Spell casting failed after {max_attempts} attempts")
        return (wrapper)
    return (decorator)


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        res = all(c.isalpha() or c.isspace() for c in name)

        if len(name) < 3 or not res:
            return (False)
        else:
            return (True)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return (f"Successfully cast {spell_name} with {power} power")


def main() -> None:
    print("Testing spell timer...")

    # fireball = spell_timer(fireball)
    @spell_timer
    def fireball() -> str:
        time.sleep(0.1)
        return ("Fireball cast!")

    print(f"Result: {fireball()}")

    print()
    print("Testing power validator...")

    @power_validator(10)
    def cast(spell_name: str, power: int) -> str:
        return (f"Casting {spell_name} with power {power}!")

    print(f"Result: {cast('Abra kadabra', 100)}")
    print(f"Result: {cast('Expelliarmus', 5)}")

    print()
    print("Testing retrying spell...")

    @retry_spell(3)
    def failing_spell() -> str:
        raise ValueError("The spell failed")

    print("Casting a spell that always fails:")
    print(f"Result: {failing_spell()}")

    @retry_spell(3)
    def successful_spell() -> str:
        return ("Spell cast successfully!")

    print("Casting a spell that works:")
    print(f"Result: {successful_spell()}")

    print()
    print("Testing MageGuild...")

    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("X12"))

    mage = MageGuild()
    print(mage.cast_spell("Fireball", 20))
    print(mage.cast_spell("Fireball", 5))


if __name__ == "__main__":
    main()
