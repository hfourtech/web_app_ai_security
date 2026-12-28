"""Shows each flaw in before.py, and that after.py closes it. Local only, no real secrets."""

import importlib.util
import os
import stat
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True


def load(folder, name):
    spec = importlib.util.spec_from_file_location(f"{folder}.{name}", HERE / folder / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class InternalService(BaseHTTPRequestHandler):
    """Stands in for something only the server can reach."""

    def do_GET(self):
        if self.path == "/redirect":
            self.send_response(302)
            self.send_header("Location", "/secret")
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"internal secret")

    def log_message(self, *args):
        pass


class Part1Ssrf(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), InternalService)
        self.origin = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.before = load("part-01-ssrf", "before")
        self.after = load("part-01-ssrf", "after")

    def test_before_reaches_the_internal_service(self):
        self.assertEqual(self.before.preview(self.origin + "/secret"), b"internal secret")

    def test_after_refuses_destinations_not_on_the_list(self):
        for url in (
            self.origin + "/secret",
            "http://169.254.169.254/",
            "file:///etc/passwd",
            "http://example.com/",  # right host, wrong scheme
            "https://example.com@127.0.0.1/",
            "https://example.com.attacker.test/",
        ):
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.after.preview(url)

    def test_after_allows_listed_origins_but_not_their_redirects(self):
        with mock.patch.object(self.after, "ALLOWED_ORIGINS", {self.origin}):
            self.assertEqual(self.after.preview(self.origin + "/page"), b"internal secret")
            with self.assertRaises(HTTPError) as caught:
                self.after.preview(self.origin + "/redirect")
            caught.exception.close()


class Part2FileModes(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "token"
        self.addCleanup(os.umask, os.umask(0o022))

    def mode(self):
        return stat.S_IMODE(self.path.stat().st_mode)

    def test_before_lets_everyone_read_the_token(self):
        load("part-02-file-modes", "before").save_token(self.path, "fake-token")
        self.assertEqual(self.mode(), 0o644)

    def test_after_is_owner_only(self):
        load("part-02-file-modes", "after").save_token(self.path, "fake-token")
        self.assertEqual(self.mode(), 0o600)

    def test_after_also_fixes_an_existing_file(self):
        self.path.write_text("a much longer old token")
        load("part-02-file-modes", "after").save_token(self.path, "fake-token")
        self.assertEqual(self.mode(), 0o600)
        self.assertEqual(self.path.read_text(), "fake-token")


class Part3ChildEnv(unittest.TestCase):
    PLUGIN = [sys.executable, "-c", "import os; print(os.environ.get('DEMO_API_KEY'))"]

    def run_with_secret(self, name):
        with mock.patch.dict(os.environ, {"DEMO_API_KEY": "fake-key"}):
            return load("part-03-child-env", name).run_plugin(self.PLUGIN).strip()

    def test_before_hands_the_secret_to_the_plugin(self):
        self.assertEqual(self.run_with_secret("before"), "fake-key")

    def test_after_keeps_it_back(self):
        self.assertEqual(self.run_with_secret("after"), "None")


if __name__ == "__main__":
    unittest.main()
