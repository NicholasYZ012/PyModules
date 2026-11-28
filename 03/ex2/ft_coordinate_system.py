import math


def calc_dist(
        cord1: tuple[float, float, float],
        cord2: tuple[float, float, float]
        ) -> float:
    dist = math.sqrt((cord1[0] - cord2[0]) ** 2 + (cord1[1] - cord2[1]) ** 2
                     + (cord1[2] - cord2[2]) ** 2)
    return round(dist, 4)


def get_player_pos() -> tuple[float, float, float]:
    cords = input('Enter new coordinates as floats '
                  'in format \'x,y,z\': ').split(',')
    cords2 = [0.0] * 3
    i = 0
    while i < 3:
        try:
            if len(cords) != 3:
                raise ValueError
            cords2[i] = float(cords[i])
        except ValueError, IndexError:
            print('Invalid syntax')
            return get_player_pos()
        else:
            i += 1
    tup = (cords2[0], cords2[1], cords2[2])
    return tup


if __name__ == "__main__":
    origin = (0, 0, 0)
    print('=== Game Coordinate System ===\n')
    print('Get a first set of coordinates')
    c1 = get_player_pos()
    print(f'Got a first tuple: {c1}\nIt includes: X={c1[0]}, '
          f'Y={c1[1]}, Z={c1[2]}')
    print(f'Distance to center: {calc_dist(c1, origin)}\n')
    print('Get a second set of coordinates')
    c2 = get_player_pos()
    print(f'Distance between the 2 sets of coordinates: {calc_dist(c1, c2)}')
