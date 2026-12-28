"""DELIBERATELY VULNERABLE: a link preview that fetches any URL it's given."""

from urllib.request import urlopen


def preview(url):
    # The caller picks the destination, so this server will fetch
    # http://localhost, http://169.254.169.254 or even file:///etc/passwd for them.
    with urlopen(url, timeout=5) as response:
        return response.read(500)
