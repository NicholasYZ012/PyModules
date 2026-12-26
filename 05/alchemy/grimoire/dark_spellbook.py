from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list:
    return ['bats', 'frogs', 'arsenic', 'eyeball']


def light_spell_record(spell_name: str, ingredients: str) -> str:
    check = validate_ingredients(ingredients)
    if 'INVALID' in check:
        return f'Spell rejected: {spell_name} ({check})'
    return f'Spell recorded: {spell_name} ({check})'
