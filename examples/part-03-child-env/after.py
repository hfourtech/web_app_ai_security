"""Fixed: the plugin gets only the variables it needs."""

import os
import subprocess

PASS_THROUGH = ("PATH", "LANG")


def run_plugin(command):
    env = {name: os.environ[name] for name in PASS_THROUGH if name in os.environ}
    return subprocess.run(command, env=env, capture_output=True, text=True, check=True).stdout


# This stops the secrets being handed over. It isn't a sandbox: the plugin still
# runs as you and can read your files. See BOX-7.
