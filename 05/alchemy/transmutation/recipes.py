import elements
from alchemy.elements import create_air
from alchemy.potions import strength_potions


def lead_to_gold() -> str:
    s = 'Recipe transmuting Lead to Gold: brew '\
        f'\'{create_air()}\' and \'{strength_potions()}\' '\
        f'mixed with \'{elements.create_fire()}\''
    return s
