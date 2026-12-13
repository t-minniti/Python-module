import elements
from ..elements import create_air
from ..potions import strength_potion


def lead_to_gold() -> str:
    return (f"Recipe transmuting Lead to Gold: "
            f"brew '{create_air()}' and '{strength_potion()}' mixed with "
            f"'{elements.create_fire()}'"
            )
