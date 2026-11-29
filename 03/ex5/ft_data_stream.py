import typing
import random


def gen_event() -> typing.Generator[tuple[str, str]]:
    player = ['Alice', 'Bob', 'Charlie', 'Dylan']
    action = [
        'eat', 'sleep', 'run', 'work', 'think', 'meditate',
        'play', 'hunt', 'climb', 'attack', 'teleport'
    ]
    while True:
        yield (random.choice(player), random.choice(action))


def consume_event(lis: list[tuple[str, str]])\
        -> typing.Generator[tuple[str, str]]:
    while True:
        n = random.randint(0, len(lis) - 1)
        tup = lis[n]
        del lis[n]
        yield tup


if __name__ == '__main__':
    gen = gen_event()
    lis = []
    for n in range(1000):
        pa = next(gen)
        print(f'Event {n}: Player {pa[0]} did action {pa[1]}')
    for n in range(10):
        lis += [next(gen)]
    print(lis)
    con = consume_event(lis)
    for n in range(len(lis)):
        print(f'Got event from list: {next(con)}')
        print(f'Remains in list: \n {lis}')
