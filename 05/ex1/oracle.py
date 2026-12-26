#! /usr/bin/env python3
import os
import sys
from dotenv import load_dotenv, dotenv_values

FIL = os.path.abspath(__file__)
DIR = os.path.dirname(FIL)
ENV = os.path.join(DIR, '.env')
IGN = os.path.join(DIR, '.gitignore')
PROD = os.path.join(DIR, '.env.production')

KEYS = ('MATRIX_MODE', 'DATABASE_URL', 'API_KEY', 'LOG_LEVEL', 'ZION_ENDPOINT')


def files_exist() -> bool:
    env = 1
    ign = 1 << 1
    flag = 0
    if os.path.isfile(ENV):
        flag ^= env
    else:
        print('.env file does not exist!')
    if os.path.isfile(IGN):
        flag ^= ign
    else:
        print('.gitignore file does not exist!')
    return flag == (env | ign)


def hardcode_secret(secret: str) -> bool:
    if not secret:
        return False
    with open(FIL) as fil:
        return secret in fil.read()


def env_ignored() -> bool:
    with open(IGN, 'r') as file:
        return '.env' in file.read()


def override_hook_exist() -> bool:
    env_val = dotenv_values(ENV)
    ori_val = {
        k: os.environ[k]
        for k, v in env_val.items()
        if k in os.environ and os.environ[k] != v
    }
    return os.path.isfile(PROD) or (all(ori_val) and bool(ori_val)) or\
        (os.getenv(KEYS[0], 'development') == 'production')


def check_configs() -> None:
    # Checks if db exists
    db = 'Connected to local instance' if bool(os.getenv(KEYS[1]))\
        else 'Not connected'
    # Checks if API exists
    api = 'Authenticated' if bool(os.getenv(KEYS[2]))\
        else 'Invalid API key'
    # Fallback to default value
    if os.getenv(KEYS[0]) != 'development'\
            or os.getenv(KEYS[0]) != 'production':
        os.environ[KEYS[0]] = 'development'
    # Checks if endpoint exists
    ntwk = 'Online' if bool(os.getenv(KEYS[4]))\
        else 'Offline'

    if os.getenv(KEYS[0]) == 'production':
        db = 'Connected to production instance' if bool(os.getenv(KEYS[1]))\
            else 'Not connected'
        os.environ[KEYS[3]] = 'WARNING'

    print(
        f'Mode: {os.getenv(KEYS[0])}\n'
        f'Database: {db}\n'
        f'API Access: {api}\n'
        f'Log Level: {os.getenv(KEYS[3])}\n'
        f'Remote Nerwork: {ntwk}'
    )


def main() -> None:
    print('\nORACLE STATUS: Consulting the configuration...\n')
    # Check if files exist
    if not files_exist():
        sys.exit(1)

    if load_dotenv(ENV, override=False):
        print('Configuration loaded:')
        check_configs()
        print('\nConfiguration security check:')
        print('[OK] No hardcoded secrets detected'\
            if not hardcode_secret(os.getenv(KEYS[2]))\
            else '[KO] Secrets found in source')
        print('[OK] .env file properly ignored by git' if env_ignored()\
            else '[KO] .env is not ignored')
        print('[OK] Production overrides available' if override_hook_exist()\
            else '[KO] Production overrides not detected')
    print('\nThe Oracle sees all configurations.')


if __name__ == '__main__':
    main()
