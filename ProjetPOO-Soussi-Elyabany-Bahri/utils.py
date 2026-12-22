def getch():
    """Read a single character from stdin without waiting for Enter (POSIX & Windows)."""
    try:
        import sys
        import termios
        import tty

        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch
    except ImportError:
        import msvcrt

        return msvcrt.getch().decode("utf-8", errors="ignore")


def sign(x):
    if x > 0:
        return 1
    return -1
