"""Fixed: only the owner can read the file, from the moment it exists."""

import os


def save_token(path, token):
    # Setting the mode at creation leaves no gap in which others could open the file.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT, 0o600)
    with os.fdopen(fd, "w") as f:
        os.fchmod(f.fileno(), 0o600)  # in case the file was already there as 644
        f.truncate(0)
        f.write(token)
