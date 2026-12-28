"""DELIBERATELY VULNERABLE: the token file gets the default permissions."""


def save_token(path, token):
    # With the usual umask (022) this creates the file as 644: everyone can read it.
    with open(path, "w") as f:
        f.write(token)
