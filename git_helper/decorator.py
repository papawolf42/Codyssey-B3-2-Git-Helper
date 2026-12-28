import functools
import sys


def handle_error(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (ValueError, OSError) as error:
            print(f"[ERROR] {error}", file=sys.stderr)
            return 1

    return wrapper
