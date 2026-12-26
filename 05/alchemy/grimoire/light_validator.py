from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    for e in light_spell_allowed_ingredients():
        if e in ingredients.casefold():
            return f'{ingredients} - VALID'
        return f'{ingredients} - INVALID'
