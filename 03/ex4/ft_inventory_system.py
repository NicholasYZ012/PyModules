import sys


def parse(argv: list[str]) -> dict[str, int]:
    inv: dict[str, int] = {}
    for duo in argv:
        try:
            proc = duo.split(':')
            if ':' not in duo or not len(proc) == 2:
                raise IndexError
            if proc[0] not in inv:
                inv[proc[0]] = int(proc[1])
            else:
                print(f'Redundant item \'{proc[0]}\' - discarding')
        except IndexError:
            print(f'Error - invalid parameter \'{proc[0]}\'')
        except ValueError:
            print(f'Quantity error for \'{proc[0]}\': invalid literal for int() with base 10: \'{proc[1]}\'')
    return inv


def anal(inv: dict[str, int]) -> None:
    totno = sum(inv.values())
    tottype = len(inv)
    hi = {'type': list(inv.keys())[0], 'val': list(inv.values())[0]}
    lo = {'type': list(inv.keys())[0], 'val': list(inv.values())[0]}
    print(f'Got inventory: {inv}')
    print(f'Item list: {list(inv.keys())}')
    print(f'Total quantity of the {tottype} items: {totno}')
    for item in inv.keys():
        perc = inv[item] / totno * 100
        print(f'Item {item} represents {round(perc, 1)}%')
        if inv[item] > hi['val']:
            hi['type'] = item
            hi['val'] = inv[item]
        if inv[item] < lo['val']:
            lo['type'] = item
            lo['val'] = inv[item]
    print(f'Item most abundant: {hi['type']} with quantity {hi['val']}')
    print(f'Item least abundant: {lo['type']} with quantity {lo['val']}')


def inv_add(inv: dict[str, int], item: str, qtt: int) -> None:
    inv.update({item: qtt})
    print(f'Updated inventory: {inv}')


if __name__ == '__main__':
    print('=== Inventory System Analysis ===')
    if len(sys.argv) == 1:
        print('Inventory is empty -- Go spelunking!')
    else:
        inv = parse(sys.argv[1:])
        anal(inv)
        inv_add(inv, 'magic_item', 1)