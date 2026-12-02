#! /usr/bin/env python3

def secure_archive(nam: str, mod: str = 'r',
                   msg: None | str = '') -> tuple[bool, str]:
    state = False
    if mod == 'r':
        verb = 'read from'
    elif mod == 'w':
        verb = 'write to'
    try:
        with open(nam, mod) as fil:
            if mod == 'r':
                res = fil.read()
            elif mod == 'w':
                fil.write(msg)
                res = msg
    except FileNotFoundError:
        print(
            f'Using \'secure_archive\' to {verb} a nonexistent file:'
        )
        res = f'[Errno 1] No such file or directory: \'{nam}\''
    except PermissionError:
        print(
            f'Using \'secure_archive\' to {verb} an inaccessible file:'
        )
        res = f'[Errno 2] Permission denied: \'{nam}\''
    except IsADirectoryError:
        print(
            f'Using \'secure_archive\' to {verb} a directory:'
        )
        res = f'[Errno 3] It is a directory: \'{nam}\''
    except NotADirectoryError:
        print(
            f'Using \'secure_archive\' to {verb} a broken path:'
        )
        res = f'[Errno 4] Path is not directory: \'{nam}\''
    except TimeoutError:
        print(f'Using \'secure_archive\' to {verb} {nam}:')
        res = '[Errno 5] Process timed out'
    except OSError:
        print(f'Using \'secure_archive\' to {verb} {nam}:')
        res = '[Errno ?] An error occured and I have no idea how you did it'
    else:
        state = True
    return (state, res)


if __name__ == '__main__':
    print('=== Cyber Archives Security ===\n')
    print(secure_archive('try.txt', 'w', 'success!'))
