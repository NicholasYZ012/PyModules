from elements import create_fire, create_water
from .elements import create_air, create_earth


def healing_potions() -> str:
    return 'Healing potion brewed with '\
        f'\'{create_earth()}\' and \'{create_air()}\''


def strength_potions() -> str:
    return 'Strength potion brewed with '\
        f'\'{create_fire()}\' and \'{create_water()}\''


# import elements
# from . import elements
# This fails because the second import overwrites the first
# An alias can be used to make this approach work
