from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed = dark_spell_allowed_ingredients()
    lower_ingredients = ingredients.lower()

    is_valid = any(item in lower_ingredients for item in allowed)

    if is_valid:
        return (f"{ingredients} VALID")
    return (f"{ingredients} INVALID")
