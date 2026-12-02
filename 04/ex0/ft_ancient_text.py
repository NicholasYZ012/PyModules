import sys
# import typing


def reader(nam: str) -> None:
    try:
        print(f'Accessing file {nam}\n---')
        fil = open(nam)
        print(fil.read())
    except FileNotFoundError:
        print(
            f'Error opening file \'{nam}\': '
            f'[Errno 1] No such file or directory: \'{nam}\''
        )
    except PermissionError:
        print(
            f'Error opening file \'{nam}\': '
            f'Errno 2] Permission denied: \'{nam}\''
        )
    except IsADirectoryError:
        print(
            f'Error opening file \'{nam}\': '
            f'Errno 3] It is a directory: \'{nam}\''
        )
    except NotADirectoryError:
        print(
            f'Error opening file \'{nam}\': '
            f'Errno 4] Path is not directory: \'{nam}\''
        )
    except TimeoutError:
        print('Process timed out')
    except OSError:
        print(
            'An error occured and I have no idea how you did it'
        )
    else:
        fil.close()
    finally:
        print(
            f'---\n'
            f'File \'{nam}\' closed'
        )


if __name__ == '__main__':
    if len(sys.argv) == 2:
        print('=== Cyber Archives Recovery ===')
        reader(sys.argv[1])
    else:
        print('Usage: ft_ancient_text.py <file>')
