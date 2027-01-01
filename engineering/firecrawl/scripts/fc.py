#!/usr/bin/env python3
"""Small Firecrawl v2 client. Standard library only, nothing to install.

  fc.py scrape URL [--format markdown ...] [--full]
  fc.py json URL --prompt TEXT [--schema FILE]
  fc.py search QUERY [--limit 5] [--read]
  fc.py map URL [--search TEXT] [--limit 100]
  fc.py batch URL URL ...
  fc.py crawl URL [--depth 2] [--limit 20]
  fc.py interact URL --step TEXT [--step TEXT ...] [--code FILE]
  fc.py job PATH   (pick up a batch or crawl that was interrupted)

Key: FIRECRAWL_API_KEY. scrape, json, search and interact also work without a key, with a daily cap.
Server: FIRECRAWL_API_URL, default https://api.firecrawl.dev. Point it at http://localhost:3002 for
Firecrawl Local. Add --raw to any command to print the whole reply as JSON.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

BASE = os.environ.get("FIRECRAWL_API_URL", "https://api.firecrawl.dev").rstrip("/")
KEY = os.environ.get("FIRECRAWL_API_KEY") or os.environ.get("FIRECRAWL_KEY_DEFAULT") or ""
NEEDS_KEY = {"map", "batch", "crawl"}
POLL_SECONDS = float(os.environ.get("FIRECRAWL_POLL_SECONDS", "3"))
MAX_WAIT = float(os.environ.get("FIRECRAWL_MAX_WAIT", "600"))

HINTS = {
    401: "The key was refused. Check FIRECRAWL_API_KEY.",
    402: "Out of credits for this month.",
    410: "This address was retired. Only /v2 works now.",
    429: "Too many requests, or the daily cap for use without a key is reached. Set FIRECRAWL_API_KEY or wait.",
}


class FirecrawlError(Exception):
    def __init__(self, message, code=None):
        super().__init__(message)
        # True when the same read may work a moment later.
        self.passing = code is None or code == 429 or code >= 500


def call(method, path, body=None, timeout=120):
    headers = {"Content-Type": "application/json"}
    if KEY:
        headers["Authorization"] = "Bearer " + KEY
    data = json.dumps(body).encode() if body is not None else None
    request = urllib.request.Request(BASE + "/v2" + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as reply:
            raw = reply.read()
    except urllib.error.HTTPError as err:
        text = err.read().decode("utf-8", "replace")[:400]
        raise FirecrawlError(f"HTTP {err.code}. {HINTS.get(err.code, '')} {text}".strip(), err.code)
    except OSError as err:  # covers refused, dropped and timed out connections
        raise FirecrawlError(f"Could not reach {BASE}: {getattr(err, 'reason', None) or err}")
    try:
        out = json.loads(raw or b"{}")
    except ValueError:
        raise FirecrawlError(f"The reply was not JSON: {raw[:200]!r}")
    if out.get("success") is False:
        raise FirecrawlError(str(out.get("error") or out), 400)
    return out


def read_again(path, tries=5):
    """Read a running job. A short outage must not lose work that was already paid for."""
    for attempt in range(tries):
        try:
            return call("GET", path)
        except FirecrawlError as err:
            if not err.passing or attempt == tries - 1:
                raise FirecrawlError(f"{err}\nThe job may still be running. Read it later with: fc.py job {path}")
            time.sleep(POLL_SECONDS * (attempt + 1))


def warn(text):
    print(f"Firecrawl warning: {text}", file=sys.stderr)


def check_page(page):
    meta = page.get("metadata") or {}
    status = meta.get("statusCode")
    if isinstance(status, int) and status >= 400:
        warn(f"the site answered {status} for {meta.get('sourceURL') or meta.get('url') or 'this page'}")
    if page.get("warning"):
        warn(page["warning"])


def wait_for(path):
    """Poll a batch or crawl until it ends, then follow every page of results."""
    started = time.time()
    while True:
        out = read_again(path)
        status = out.get("status")
        if status == "completed":
            break
        if status in ("failed", "cancelled"):
            raise FirecrawlError(f"The job {status}: {out.get('error') or ''}".strip())
        if time.time() - started > MAX_WAIT:
            raise FirecrawlError(f"Still {status} after {int(MAX_WAIT)} seconds. Read it later with: fc.py job {path}")
        time.sleep(POLL_SECONDS)
    pages = list(out.get("data") or [])
    following = out.get("next")
    while following:
        if not following.startswith(BASE + "/v2/"):
            raise FirecrawlError("The next page of results points to another server, so it was not opened.")
        more = read_again(following[len(BASE + "/v2"):])
        pages += more.get("data") or []
        following = more.get("next")
    for page in pages:
        check_page(page)
    total = out.get("total")
    if isinstance(total, int) and total > len(pages):
        warn(f"{total - len(pages)} of {total} pages did not come back. See: fc.py job {path}/errors --raw")
    return {**out, "data": pages, "next": None}


def show_pages(pages):
    for page in pages:
        meta = page.get("metadata") or {}
        print(f"### {meta.get('title') or ''} {meta.get('sourceURL') or meta.get('url') or ''}".strip())
        print(page.get("markdown") or "")
        print()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)

    def add(name):
        command = sub.add_parser(name)
        command.add_argument("--raw", action="store_true")
        return command

    p = add("scrape")
    p.add_argument("url")
    p.add_argument("--format", action="append")
    p.add_argument("--full", action="store_true", help="keep menus and footers")
    p = add("json")
    p.add_argument("url")
    p.add_argument("--prompt", required=True)
    p.add_argument("--schema", help="file that holds a JSON Schema")
    p = add("search")
    p.add_argument("query")
    p.add_argument("--limit", type=int, default=5)
    p.add_argument("--read", action="store_true", help="also read each page, costs more credits")
    p = add("map")
    p.add_argument("url")
    p.add_argument("--search")
    p.add_argument("--limit", type=int, default=100)
    p = add("batch")
    p.add_argument("urls", nargs="+")
    p = add("crawl")
    p.add_argument("url")
    p.add_argument("--depth", type=int, default=2)
    p.add_argument("--limit", type=int, default=20)
    p = add("job")
    p.add_argument("path", help="the path that an interrupted batch or crawl printed")
    p = add("interact")
    p.add_argument("url")
    p.add_argument("--step", action="append", default=[], help="one action in plain words, can be repeated")
    p.add_argument("--code", help="file of Playwright code to run after the steps")
    args = parser.parse_args(argv)

    if args.cmd in NEEDS_KEY and not KEY and BASE == "https://api.firecrawl.dev":
        raise FirecrawlError(f"{args.cmd} needs a key. Set FIRECRAWL_API_KEY.")

    reading = {"formats": ["markdown"], "onlyMainContent": True}
    if args.cmd == "scrape":
        body = {"url": args.url, "formats": args.format or ["markdown"], "onlyMainContent": not args.full}
        out = call("POST", "/scrape", body)
        check_page(out.get("data") or {})
        text = (out.get("data") or {}).get("markdown")
        show = (lambda: print(text)) if text and not args.format else None
    elif args.cmd == "json":
        wanted = {"type": "json", "prompt": args.prompt}
        if args.schema:
            with open(args.schema, encoding="utf-8") as handle:
                wanted["schema"] = json.load(handle)
        out = call("POST", "/scrape", {"url": args.url, "formats": [wanted]})
        check_page(out.get("data") or {})
        show = lambda: print(json.dumps((out.get("data") or {}).get("json"), indent=2, ensure_ascii=False))
    elif args.cmd == "search":
        body = {"query": args.query, "limit": args.limit}
        if args.read:
            body["scrapeOptions"] = reading
        out = call("POST", "/search", body)

        def show():
            for hit in (out.get("data") or {}).get("web") or []:
                print(f"### {hit.get('title') or ''}\n{hit.get('url') or ''}")
                print((hit.get("markdown") or hit.get("description") or "")[:1500] + "\n")
    elif args.cmd == "map":
        body = {"url": args.url, "limit": args.limit}
        if args.search:
            body["search"] = args.search
        out = call("POST", "/map", body)
        show = lambda: print("\n".join(link["url"] for link in out.get("links") or []))
    elif args.cmd in ("batch", "crawl"):
        if args.cmd == "batch":
            path, body = "/batch/scrape", {"urls": args.urls, **reading}
        else:
            path = "/crawl"
            body = {"url": args.url, "maxDiscoveryDepth": args.depth, "limit": args.limit, "scrapeOptions": reading}
        job = call("POST", path, body)
        print(f"Started {path}/{job['id']}", file=sys.stderr)
        if job.get("invalidURLs"):
            warn("these addresses were skipped: " + ", ".join(job["invalidURLs"]))
        out = wait_for(f"{path}/{job['id']}")
        show = lambda: show_pages(out["data"])
    elif args.cmd == "job":
        if not args.path.startswith(("/batch/scrape/", "/crawl/")):
            raise FirecrawlError("Give the path as it was printed, such as /crawl/ID.")
        if args.path.endswith("/errors"):
            out, show = call("GET", args.path), None
        else:
            out = wait_for(args.path)
            show = lambda: show_pages(out["data"])
    else:
        actions = [{"prompt": step} for step in args.step]
        if args.code:
            with open(args.code, encoding="utf-8") as handle:
                actions.append({"code": handle.read(), "language": "node"})
        if not actions:
            raise FirecrawlError("Give at least one --step or a --code file.")
        page = (call("POST", "/scrape", {"url": args.url, "formats": ["markdown"]}).get("data") or {})
        check_page(page)
        scrape_id = (page.get("metadata") or {}).get("scrapeId")
        if not scrape_id:
            raise FirecrawlError("The page was read, but no session id came back, so there is nothing to step through.")
        session = f"/scrape/{scrape_id}/interact"
        replies = []
        try:
            for action in actions:
                replies.append(call("POST", session, action, timeout=300))
        finally:
            # Ends only the browser session that this command opened, even when its first step failed.
            try:
                call("DELETE", session)
            except FirecrawlError as err:
                print(f"Firecrawl: the session may still be open. {err}", file=sys.stderr)
        out = {"success": True, "steps": replies}
        show = lambda: [print(r.get("output") or r.get("result") or json.dumps(r)) for r in replies]

    if args.raw or show is None:
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        show()


if __name__ == "__main__":
    try:
        main()
    except FirecrawlError as err:
        print(f"Firecrawl: {err}", file=sys.stderr)
        sys.exit(1)
