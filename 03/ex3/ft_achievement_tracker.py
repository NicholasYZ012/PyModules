import random


# random.sample is used because it selects without replacement
# unlike random.choices
def gen_player_achievements(acv: list[str]) -> set[str]:
    gen = set(random.sample(acv, random.randint(6, len(acv) // 2)))
    return gen


if __name__ == '__main__':
    acv = [
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
        'Collector Supreme', 'Untouchable', 'Sharp Mind', 'Boss Slayer',
        'Prospector', 'Beholder', 'Trespasser', 'First Steps', 'Enigma',
        'God Slayer', 'Destroyer of Worlds', 'Mythseeker', 'The One',
        'Pacifist', 'Charmer', 'Sylvian Hero', 'Tonguespeaking',
        'Reformist', 'Mazerunner', 'King in Yellow', 'Unveiled',
        'The Illusionist', 'The Architect'
    ]
    print('=== Achievement Tracker System ===')
    alice = gen_player_achievements(acv)
    bob = gen_player_achievements(acv)
    charlie = gen_player_achievements(acv)
    dylan = gen_player_achievements(acv)
    print(f'Player Alice: {alice}')
    print(f'Player Bob: {bob}')
    print(f'Player Charlie: {charlie}')
    print(f'Player Dylan: {dylan}')
    print(f'\nAll distinct achievements\n\
          {set.union(alice, bob, charlie, dylan)}')
    print(f'\nCommon achievement\n\
          {set.intersection(alice, bob, charlie, dylan)}')
    print('\n=== Unique achievements ===\n')
    print(f'Alice: {set.difference(alice - bob - charlie - dylan)}')
    print(f'Bob: {set.difference(bob - alice - charlie - dylan)}')
    print(f'Charlie: {set.difference(charlie - bob - alice - dylan)}')
    print(f'Dylan: {set.difference(dylan, bob, charlie, alice)}')
    print('\n=== Remaining achievements ===\n')
    print(f'Alice: {set.difference(set(acv), alice)}\n')
    print(f'Bob: {set.difference(set(acv), bob)}\n')
    print(f'Charlie: {set.difference(set(acv), charlie)}\n')
    print(f'Dylan: {set.difference(set(acv), dylan)}\n')
