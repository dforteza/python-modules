from collections.abc import Callable

# === FUNCTIONS ===


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple[str, str]:
        result = (spell1(target, power), spell2(target, power))
        return (result)
    return (combined)


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target: str, power: int) -> str:
        result = base_spell(target, power * multiplier)
        return (result)
    return (amplified)


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def conditional(target: str, power: int) -> str:
        if condition(target, power):
            return (spell(target, power))
        else:
            return ("Spell fizzled")
    return (conditional)


def spell_sequence(spells: list[Callable]) -> Callable:
    def apply(target: str, power: int) -> list[str]:
        new_spells = [x(target, power) for x in spells]
        return (new_spells)
    return (apply)

# === MAIN ===


def fireball(target: str, power: int) -> str:
    return (f"(A) Fireball hits {target} for {power} damage")


def heal(target: str, power: int) -> str:
    return (f"(H) Heal restores {target} for {power} HP")


def is_strong(target: str, power: int) -> bool:
    return (power >= 20)


def higher_magic() -> None:
    # DATA
    test_values: list[int] = [99, 16, 1]
    test_targets: list[str] = ['PEKKA', 'GOBLIN', 'LARRY']
    target = test_targets[0]
    power = test_values[0]
    multiplier = 3

    # RES
    print("=== spell combiner ===")
    combined = spell_combiner(fireball, heal)
    first, second = combined(target, power)
    print(f"Combined spell result: {first} --- {second}")
    print()

    print("=== power amplifier ===")
    print(f"Original: {fireball(target, power)}")

    mega_fireball = power_amplifier(fireball, multiplier)
    print(f"Amplified: {mega_fireball(target, power)}")
    print()

    print("=== conditional caster ===")
    safe_fireball = conditional_caster(is_strong, fireball)
    for value in test_values:
        print(f"Power {value}: {safe_fireball(target, value)}")
    print()

    print("=== spell sequence ===")
    sequence = spell_sequence([fireball, heal, mega_fireball])
    for result in sequence(target, power):
        print(result)


if __name__ == "__main__":
    higher_magic()
