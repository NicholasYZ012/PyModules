import random


if __name__ == '__main__':
    print('=== Game Data Alchemist ===\n')
    init = [
        'Alice', 'bob', 'Charlie', 'dylan', 'Emma',
        'Gregory', 'john', 'kevin', 'Liam'
    ]
    capall = [x.capitalize() for x in init]
    cap = [x for x in init if x[0].isupper()]
    scoredic = {x: random.randint(1, 1000) for x in capall}
    tot = 0
    for key in scoredic:
        tot += scoredic[key]
    average = round(tot / len(scoredic), 2)
    hiscore = {x: scoredic[x] for x in scoredic if scoredic[x] > average}
    print(f'Initial list of players: {init}')
    print(f'New list with all names capitalize: {capall}')
    print(f'Only capitalised names: {cap}\n')
    print(f'Score dict: {scoredic}')
    print(f'Score average is {average}')
    print(f'High scores: {hiscore}')
