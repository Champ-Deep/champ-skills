"""Runs fc.py against a made-up local server that follows Firecrawl's v2 request shapes."""
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

FC = Path(__file__).resolve().parents[1] / "scripts" / "fc.py"
ALLOWED = {
    "/v2/scrape": {"url", "formats", "onlyMainContent"},
    "/v2/search": {"query", "limit", "scrapeOptions"},
    "/v2/map": {"url", "limit", "search"},
    "/v2/batch/scrape": {"urls", "formats", "onlyMainContent"},
    "/v2/crawl": {"url", "maxDiscoveryDepth", "limit", "scrapeOptions"},
    "/v2/scrape/s1/interact": {"prompt", "code", "language", "timeout"},
}


def page(n):
    return {"markdown": f"made-up page {n}", "metadata": {"title": f"T{n}", "sourceURL": f"https://x.test/{n}", "scrapeId": "s1"}}


class Fake(BaseHTTPRequestHandler):
    log, polls = [], 0

    def log_message(self, *args):
        pass

    def send(self, code, body):
        raw = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def handle_any(self, method):
        size = int(self.headers.get("Content-Length") or 0)
        body = json.loads(self.rfile.read(size)) if size else {}
        Fake.log.append((method, self.path, body, self.headers.get("Authorization")))
        base = f"http://127.0.0.1:{self.server.server_port}"
        if not self.path.startswith("/v2/"):
            return self.send(410, {"success": False, "error": "retired"})
        if method == "POST":
            extra = set(body) - ALLOWED.get(self.path, set())
            if self.path not in ALLOWED or extra:
                return self.send(400, {"success": False, "error": f"unknown {extra or self.path}"})
        url = body.get("url", "")
        if "notjson" in url:
            self.send_response(200)
            self.send_header("Content-Length", "6")
            self.end_headers()
            return self.wfile.write(b"<html>")
        if "nocredit" in url:
            return self.send(402, {"success": False, "error": "no credits"})
        if self.path == "/v2/scrape":
            out = page(1)
            if "gone" in url:
                out["metadata"]["statusCode"] = 404
            if "nosession" in url:
                del out["metadata"]["scrapeId"]
            if isinstance(body["formats"][0], dict):
                out["json"] = {"plan": "Made Up", "price": 5}
            return self.send(200, {"success": True, "data": out})
        if self.path == "/v2/search":
            return self.send(200, {"success": True, "data": {"web": [{"url": "https://x.test/r", "title": "R", "description": "found"}]}})
        if self.path == "/v2/map":
            return self.send(200, {"success": True, "links": [{"url": "https://x.test/a", "title": "A"}, {"url": "https://x.test/b"}]})
        if self.path in ("/v2/batch/scrape", "/v2/crawl"):
            return self.send(200, {"success": True, "invalidURLs": ["nonsense"] if "nonsense" in body.get("urls", []) else [], "id": "evil" if "evil" in url else "bad" if "bad" in url else "j1"})
        if self.path.endswith("/bad"):
            return self.send(200, {"success": True, "status": "failed", "data": []})
        if self.path.endswith("/evil"):
            return self.send(200, {"success": True, "status": "completed", "data": [], "next": "https://other.test/v2/steal"})
        if self.path.endswith("?skip=1"):
            return self.send(200, {"success": True, "status": "completed", "data": [page(2)]})
        if self.path.endswith("/j1"):
            Fake.polls += 1
            if Fake.polls == 1:
                return self.send(429, {"success": False, "error": "slow down"})
            if Fake.polls < 3:
                return self.send(200, {"success": True, "status": "scraping", "data": []})
            return self.send(200, {"success": True, "status": "completed", "data": [page(1)], "next": f"{base}{self.path}?skip=1"})
        if self.path.endswith("/interact"):
            if "explode" in body.get("prompt", ""):
                return self.send(500, {"success": False, "error": "boom"})
            return self.send(200, {"success": True, "output": "did: " + body.get("prompt", "closed")})
        self.send(404, {"success": False, "error": "missing"})

    def do_GET(self):
        self.handle_any("GET")

    def do_POST(self):
        self.handle_any("POST")

    def do_DELETE(self):
        self.handle_any("DELETE")


class FirecrawlClient(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        Fake.log, Fake.polls = [], 0

    def run_fc(self, *args, **extra):
        env = {k: v for k, v in os.environ.items() if not k.startswith("FIRECRAWL")}
        env.update(FIRECRAWL_API_URL=f"http://127.0.0.1:{self.server.server_port}", FIRECRAWL_API_KEY="made-up",
                   FIRECRAWL_POLL_SECONDS="0", no_proxy="127.0.0.1", NO_PROXY="127.0.0.1")
        env.update(extra)
        return subprocess.run([sys.executable, str(FC), *args], env=env, capture_output=True, text=True, timeout=30)

    def good(self, *args):
        done = self.run_fc(*args)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout

    def test_scrape_sends_key_and_prints_text(self):
        self.assertIn("made-up page 1", self.good("scrape", "https://x.test"))
        self.assertEqual(Fake.log[0][3], "Bearer made-up")

    def test_json(self):
        self.assertEqual(json.loads(self.good("json", "https://x.test", "--prompt", "plans"))["price"], 5)

    def test_search_reads_data_web(self):
        self.assertIn("https://x.test/r", self.good("search", "made up"))

    def test_map_prints_addresses(self):
        self.assertEqual(self.good("map", "https://x.test").split(), ["https://x.test/a", "https://x.test/b"])

    def test_batch_waits_and_follows_next_page(self):
        out = self.good("batch", "https://x.test/1", "https://x.test/2")
        self.assertIn("made-up page 1", out)
        self.assertIn("made-up page 2", out)

    def test_crawl_always_has_a_limit(self):
        self.good("crawl", "https://x.test")
        self.assertEqual(Fake.log[0][2]["limit"], 20)

    def test_failed_crawl_is_an_error(self):
        done = self.run_fc("crawl", "https://bad.test")
        self.assertEqual(done.returncode, 1)
        self.assertIn("failed", done.stderr)

    def test_next_page_on_another_server_is_refused(self):
        done = self.run_fc("crawl", "https://evil.test")
        self.assertEqual(done.returncode, 1)
        self.assertIn("another server", done.stderr)

    def test_interact_closes_its_session(self):
        self.assertIn("did: open pricing", self.good("interact", "https://x.test", "--step", "open pricing"))
        self.assertEqual(Fake.log[-1][:2], ("DELETE", "/v2/scrape/s1/interact"))

    def test_interact_closes_its_session_when_the_first_step_fails(self):
        self.assertEqual(self.run_fc("interact", "https://x.test", "--step", "explode").returncode, 1)
        self.assertEqual(Fake.log[-1][0], "DELETE")

    def test_batch_names_skipped_addresses(self):
        done = self.run_fc("batch", "https://x.test/1", "nonsense")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn("skipped: nonsense", done.stderr)

    def test_interrupted_job_can_be_picked_up(self):
        self.assertIn("made-up page 2", self.good("job", "/crawl/j1"))

    def test_page_that_is_gone_is_flagged(self):
        self.assertIn("answered 404", self.run_fc("scrape", "https://gone.test").stderr)

    def test_reply_that_is_not_json_is_plain(self):
        done = self.run_fc("scrape", "https://notjson.test")
        self.assertEqual(done.returncode, 1)
        self.assertNotIn("Traceback", done.stderr)

    def test_interact_without_session_id_is_plain(self):
        done = self.run_fc("interact", "https://nosession.test", "--step", "x")
        self.assertIn("no session id", done.stderr)

    def test_interact_runs_code(self):
        path = Path(tempfile.mkdtemp()) / "steps.js"
        path.write_text("await page.click('#made-up')")
        self.good("interact", "https://x.test", "--code", str(path))
        self.assertIn("#made-up", Fake.log[1][2]["code"])

    def test_unreachable_server_is_plain(self):
        done = self.run_fc("scrape", "https://x.test", FIRECRAWL_API_URL="http://127.0.0.1:9")
        self.assertIn("Could not reach", done.stderr)
        self.assertNotIn("Traceback", done.stderr)

    def test_out_of_credits_is_plain(self):
        self.assertIn("Out of credits", self.run_fc("scrape", "https://nocredit.test").stderr)

    def test_crawl_without_key_stops_before_calling(self):
        done = self.run_fc("crawl", "https://x.test", FIRECRAWL_API_KEY="", FIRECRAWL_API_URL="https://api.firecrawl.dev")
        self.assertIn("needs a key", done.stderr)


if __name__ == "__main__":
    unittest.main()
