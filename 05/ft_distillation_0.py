#! /usr/bin/env python3
from alchemy import potions


if __name__ == '__main__':
    print(
        '=== Distillation 0 ===\n'
        'Direct access to alchemy/potions.py\n'
        f'Testing strength_potion: {potions.strength_potions()}\n'
        f'Testing healing_potion: {potions.healing_potions()}\n'
    )
