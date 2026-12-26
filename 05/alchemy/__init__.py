# define __all__ variable which is used when importing *
__all__ = ['create_air']

# '.' is important because it allows imports relative to this package
# without the . this becomes an absolute import which searches sys.path
# which only has top-level installed packages, site-packages, and
# the current working directory
from .elements import create_air
