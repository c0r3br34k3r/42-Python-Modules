def validate_ingredients(ingredients: str) -> str:
    if any(
        element in ingredients.lower()
        for element in ("fire", "water", "earth", "air")
    ):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
