"""Fixed: only fetch from places we chose, and don't follow redirects elsewhere."""

from urllib.parse import urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, build_opener

# Scheme, host and port together. List only what the feature needs.
ALLOWED_ORIGINS = {"https://example.com"}


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # urllib then raises HTTPError instead of following it


def preview(url):
    parts = urlsplit(url)
    if f"{parts.scheme}://{parts.netloc}" not in ALLOWED_ORIGINS:
        raise ValueError("destination not allowed")
    # Fetch the URL we checked, rebuilt from its parts, not the raw input.
    with build_opener(NoRedirects).open(urlunsplit(parts), timeout=5) as response:
        return response.read(500)


# If you must fetch any public site, an allowlist won't do. Use an egress proxy
# or a vetted library that checks the address after DNS resolution. See NET-1.
