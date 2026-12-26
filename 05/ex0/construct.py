import sys
import os
import site


def in_venv() -> bool:
    return sys.base_prefix != sys.prefix


if __name__ == '__main__':
    print('\nLABORATORY STATUS: ', end='')
    if not in_venv():
        print('!!! OPEN !!!\n')
    else:
        print('SEALED\n')
    print('Current Python: ', end='')
    print(sys.executable)
    print('Virtual Environment: ', end='')
    if in_venv():
        print(os.path.basename(sys.prefix))
        print(f'Environment Path: {sys.prefix}\n')
        print(
            'SUCCESS: You are working in an isolated environment!\n'
            'Safe to install reagents without affecting the global system\n\n'
            f'Reagent installation path:\n{site.getsitepackages()[0]}'
        )
    else:
        print('None detected\n')
        print(
            'WARNING: You are in the global environment!\n'
            'Every reagent you install here leaks into the whole system.\n\n'
            'To seal the laboratory, run:\n'
            'python3 -m venv lab_env\n'
            'source lab_env/bin/activate # On Unix\n'
            'lab_env\\Scripts\\activate # On Windows\n\n'
            'Then run this program again'
        )
