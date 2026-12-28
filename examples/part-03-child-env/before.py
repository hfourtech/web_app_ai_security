"""DELIBERATELY VULNERABLE: a plugin runs with every secret this process holds."""

import subprocess


def run_plugin(command):
    # No env= means the child gets a copy of all our environment variables.
    return subprocess.run(command, capture_output=True, text=True, check=True).stdout
