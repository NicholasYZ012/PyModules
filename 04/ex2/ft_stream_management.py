#! /usr/bin/env python3
import sys
# import typing


def augmenter(txt: str) -> str:
    lst = txt.splitlines()
    new = ''
    for line in lst:
        new += line + '#\n'
    print(new, end='')
    return new


def ft_input(txt: str) -> str:
    sys.stdout.write(txt)
    sys.stdout.flush()
    ans = sys.stdin.readline().rstrip()
    return ans


def reader(nam: str) -> None | str:
    print(f'Accessing file {nam}\n---\n')
    try:
        fil = open(nam)
        txt = fil.read()
    except FileNotFoundError:
        print(
            f'[STDERR] Error opening file \'{nam}\': '
            f'[Errno 1] No such file or directory: \'{nam}\'',
            file=sys.stderr
        )
    except PermissionError:
        print(
            f'[STDERR] Error opening file \'{nam}\': '
            f'[Errno 2] Permission denied: \'{nam}\'',
            file=sys.stderr
        )
    except IsADirectoryError:
        print(
            f'[STDERR] Error opening file \'{nam}\': '
            f'[Errno 3] It is a directory: \'{nam}\'',
            file=sys.stderr
        )
    except NotADirectoryError:
        print(
            f'[STDERR] Error opening file \'{nam}\': '
            f'[Errno 4] Path is not directory: \'{nam}\'',
            file=sys.stderr
        )
    except TimeoutError:
        print('[Errno 5] Process timed out', file=sys.stderr)
    except OSError:
        print(
            '[Errno ?] An error occured and I have no idea how you did it',
            file=sys.stderr
        )
    finally:
        fil.close()
    if txt is None:
        return None
    print(txt)
    print(
        f'\n---\n'
        f'File \'{nam}\' closed\n'
    )
    return txt


def overwriter(txt: str) -> None:
    print('Transform data:\n---\n')
    new = augmenter(txt)
    print('\n---')
    new_name = ft_input('Enter new file name (or empty): ')
    if new_name != '':
        print(f'Saving data to {new_name}')
        try:
            fil = open(new_name, 'w')
            fil.write(new)
        except PermissionError:
            print(
                f'[STDERR] Error opening file \'{new_name}\': '
                f'[Errno 2] Permission denied: \'{new_name}\'',
                file=sys.stderr
            )
        except IsADirectoryError:
            print(
                f'[STDERR] Error opening file \'{new_name}\': '
                f'[Errno 3] It is a directory: \'{new_name}\'',
                file=sys.stderr
            )
        except NotADirectoryError:
            print(
                f'[STDERR] Error opening file \'{new_name}\': '
                f'[Errno 4] Path is not directory: \'{new_name}\'',
                file=sys.stderr
            )
        except TimeoutError:
            print('[Errno 5] Process timed out', file=sys.stderr)
        except OSError:
            print(
                '[Errno ?] An error occured and I have no idea how you did it',
                file=sys.stderr
            )
        finally:
            fil.close()
        print(f'Data saved in file {new_name}')
    else:
        print('Not saving data')


if __name__ == '__main__':
    if len(sys.argv) == 2:
        print('=== Cyber Archives Recovery & Preservation ===')
        txt = reader(sys.argv[1])
        if txt is not None:
            overwriter(txt)
    else:
        print('Usage: ft_ancient_text.py <file>')
