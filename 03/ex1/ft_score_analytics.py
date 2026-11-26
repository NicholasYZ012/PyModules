import sys


def processing(scores: list[str]) -> None:
    n = len(scores)
    points = [0] * n
    i = 0
    while i < n or n == 0:
        if n == 0:
            print('No scores provided. Usage: python3 '
                  'ft_score_analytics.py <score1> <score2> ...')
            return
        try:
            points[i] = int(scores[i])
        except ValueError:
            print(f'Invalid parameter: \'{scores[i]}\'')
            del scores[i]
            n -= 1
        else:
            i += 1
    stats = {
        'plycount': n,
        'totscore': sum(points),
        'avgscore': sum(points) // len(points),
        'max': max(points),
        'min': min(points),
        'range': max(points) - min(points)
        }
    print('=== Player Score Analytics ===')
    print(f'Submitted scores: {scores}')
    print(f'Total players: {stats["plycount"]}')
    print(f'Total score: {stats["totscore"]}')
    print(f'Average score: {stats["avgscore"]}')
    print(f'High score: {stats["max"]}')
    print(f'Low score: {stats["min"]}')
    print(f'Score range: {stats["range"]}')


if __name__ == '__main__':
    processing(sys.argv[1:])
