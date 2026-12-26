#! /usr/bin/env python3
import importlib.metadata as meta


def tips() -> None:
    print(
        '\npip vs Poetry:\n'
        '  requirements.txt declares what to install;'
        'pip resolves it at install time.\n'
        '  pyproject.toml declares the same constraints, '
        'and Poetry pins the resolved\n'
        '  versions in poetry.lock so every install is identical.\n'
    )


if __name__ == '__main__':
    suc = {
        'numpy': False,
        'pandas': False
    }
    print('\nREAGENT STATUS: Loading reagents...\n')
    with open('requirements.txt') as fil:
        req = fil.read().splitlines()
    flavor = {
        'numpy': 'Numerical computation ready',
        'pandas': 'Data manipulation ready'
    }
    for i in req:
        try:
            info = meta.metadata(i)
            print(
                f'[OK] {info['Name']} ({info['Version']}) - '
                f'{flavor[i]}'
            )
        except meta.PackageNotFoundError:
            print(
                f'[KO] {i} - Package not installed'
            )
        else:
            suc[i] = True
    tips()
    if all(suc.values()):
        print('All reagents present and accounted for.')
    else:
        print(
            'Some reagents are not present!!!\n\n'
            'Install with pip: pip install -r /path/to/requirements.txt\n'
            'Install with Poetry: Run \'poetry\' install in same directory as '
            'pyproject.toml'
        )
