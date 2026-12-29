"""Tests for proof.py, the proof-first checker.

Run from anywhere:
  python3 -m unittest discover -s engineering/proof-first/kit/tests -v

The selftest inside proof.py plants a bad and a good sample for every rule.
These tests cover what the selftest cannot: the command line, exit codes,
the whole-file check that skills run on what they build, config handling,
and that every copy of proof.py in this repo matches the kit's.
"""
import io
import os
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KIT)
import proof  # noqa: E402

EM, EN, SECTION = chr(0x2014), chr(0x2013), chr(0xA7)

BAD_PAGE = """<!DOCTYPE html><html><head><style>
main { max-width: 760px; margin: 0 auto; }
.btn-primary { border-radius: 999px; font-weight: 700; }
.client-logo { background: #fff; padding: 12px; }
.eyebrow::before { content: ''; display: inline-block; width: 24px; height: 1px; background: currentColor; }
</style></head><body><main>
<p class="eyebrow">Results</p>
<h1>Fast %s and cheap</h1>
<span>%s 01</span>
<p>We leverage data to move faster.</p>
<a class="btn" data-mk="magnetic">Book</a>
<a class="btn" data-mk="magnetic">Pricing</a>
<button data-mk="magnetic">Send</button>
</main></body></html>
""" % (EM, SECTION)

CLEAN_PAGE = """<!DOCTYPE html><html><head><style>
main { max-width: none; padding: 0 clamp(16px,4vw,72px); }
.btn-primary { border-radius: 4px; font-weight: 500; }
.client-logo { background: transparent; }
.eyebrow { letter-spacing: .12em; text-transform: uppercase; }
</style></head><body><main>
<p class="eyebrow">Results</p>
<h1>Fast and cheap, from 2026 to 2027</h1>
<p>Your Apollo or Seamless.AI subscription has contacts you cannot use yet.</p>
<a class="btn" data-mk="magnetic">Book</a>
<a class="btn" data-mk="swap">Pricing</a>
<button data-mk="shine">Send</button>
</main></body></html>
"""

EXPECTED = {"full-width-page", "rectangular-cta", "cta-not-bold", "logo-no-white-box",
            "no-rule-before-eyebrow", "no-dashes", "no-section-sign", "no-slop-words",
            "vary-button-motion"}


def run(argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = proof.main(argv)
    return code, buf.getvalue()


class SelftestTest(unittest.TestCase):
    def test_every_planted_case_behaves(self):
        code, out = run(["selftest", "--config", os.devnull])
        self.assertEqual(code, 0, out)
        self.assertIn("selftest passed", out)


class CheckModeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def write(self, name, text):
        path = os.path.join(self.tmp.name, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path

    def rules_in(self, path):
        cfg = proof.load_config(None)
        with open(path, encoding="utf-8") as fh:
            return {f.rule for f in proof.check_rules(path, fh.read(), None, cfg, True)}

    def test_bad_page_trips_every_page_rule(self):
        path = self.write("page.html", BAD_PAGE)
        self.assertEqual(EXPECTED - self.rules_in(path), set())
        code, out = run(["check", path, "--config", os.devnull])
        self.assertEqual(code, 1, out)

    def test_clean_page_passes(self):
        path = self.write("page.html", CLEAN_PAGE)
        code, out = run(["check", path, "--config", os.devnull])
        self.assertEqual(code, 0, out)
        self.assertIn("0 findings", out)

    def test_slop_signs_page(self):
        """Champ's 21 signs: one page that breaks them, the same page without them."""
        bad = """<!DOCTYPE html><html><head><style>
:root{--paper:#FAF6EE}body{background:var(--paper)}
.hero{background:linear-gradient(135deg,#6D08BE,#DD1286)}
.nav{backdrop-filter:blur(12px)}
.live-dot{width:8px;height:8px;border-radius:50%;animation:pulse 2s infinite}
.flow path{stroke:#F26722;filter:drop-shadow(0 0 6px #F26722)}
</style></head><body><section class="hero"><h1>Data your team will <em>actually</em> use</h1>
<p>Move fast. No clutter, just a quiet place to work.</p><div class="mock-dashboard"><p>Pipeline</p></div></section>
<section><span>01</span><h2>🚀 Launch</h2></section><section><span>02</span><h2>Grow</h2></section>
<div class="bento-grid"><i data-lucide="sparkles"></i><p>Everything in one tile grid.</p></div>
<div class="logos"><span>Acme</span></div><blockquote>"It paid for itself."<cite>Sarah, Head of Sales</cite></blockquote>
</body></html>"""
        got = {r for r in self.rules_in(self.write("bad.html", bad)) if r.startswith("slop-")}
        self.assertEqual({int(r[5:7]) for r in got}, {1, 2, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20})
        good = """<!DOCTYPE html><html><head><style>
body{background:#fff}.hero{background:#6D08BE}.nav{background:#fff}.flow path{stroke:#F26722}
</style></head><body><section class="hero"><h1>Data your team will use</h1>
<p>Send us the list on Monday and get it back checked on Wednesday.</p></section>
<section><h2>What is in a record</h2></section><section><h2>How we check it</h2></section></body></html>"""
        self.assertEqual(self.rules_in(self.write("good.html", good)), set())
        cfg = proof.load_config(None)
        cfg["rules"]["slop_signs"] = False
        self.assertFalse([f for f in proof.check_rules("bad.html", bad, None, cfg, True) if f.rule.startswith("slop-")])

    def test_template_library_passes_the_gate(self):
        root = repo_root(KIT)
        lib = os.path.join(root or "", "design/template-library/src")
        if not root or not os.path.isdir(lib):
            self.skipTest("template library not in this checkout")
        code, out = run(["check", os.path.join(lib, "kit.css"), os.path.join(lib, "kit.js"), os.path.join(lib, "pages"), "--config", os.devnull])
        self.assertEqual(code, 0, "Pages start from these templates, so they must be clean:\n" + out)

    def test_folder_is_walked_and_dependencies_skipped(self):
        self.write("site/index.html", BAD_PAGE)
        self.write("site/node_modules/pkg/readme.md", "Fast %s and cheap" % EM)
        self.write("site/notes.md", "Plain words only.")
        code, out = run(["check", os.path.join(self.tmp.name, "site"), "--config", os.devnull])
        self.assertEqual(code, 1, out)
        self.assertIn("2 files read whole", out)
        self.assertNotIn("node_modules", out)

    def test_markdown_dash_and_range(self):
        path = self.write("memo.md", "The plan runs 2026%s2027.\n" % EN)
        self.assertIn("no-dashes", self.rules_in(path))

    def test_missing_path_fails_and_no_path_is_a_usage_error(self):
        code, _ = run(["check", os.path.join(self.tmp.name, "nope.html"), "--config", os.devnull])
        self.assertEqual(code, 1)
        code, _ = run(["check", "--config", os.devnull])
        self.assertEqual(code, 2)

    def test_office_files_are_read(self):
        import zipfile
        path = os.path.join(self.tmp.name, "memo.docx")
        body = ('<w:document><w:body><w:p><w:r><w:t>Fast %s and cheap</w:t></w:r></w:p>'
                '<w:p><w:r><w:t>We leverage data.</w:t></w:r></w:p></w:body></w:document>') % EM
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("word/document.xml", body)
        code, out = run(["check", path, "--config", os.devnull])
        self.assertEqual(code, 1, out)
        self.assertIn("no-dashes", out)
        self.assertIn("no-slop-words", out)
        self.assertIn("1 file read whole", out)

    def test_unread_file_types_are_not_a_pass(self):
        path = self.write("deck.pdf", "%PDF-1.7 Fast " + EM + " and cheap")
        code, out = run(["check", path, "--config", os.devnull])
        self.assertEqual(code, 1, out)
        self.assertIn("NOT CHECKED", out)
        self.assertIn("0 files read whole", out)

    def test_a_stray_byte_does_not_skip_the_file(self):
        path = os.path.join(self.tmp.name, "page.html")
        with open(path, "wb") as fh:
            fh.write(b"<p>caf\xe9</p>\n<p>Fast " + EM.encode("utf-8") + b" and cheap</p>\n")
        code, out = run(["check", path, "--config", os.devnull])
        self.assertEqual(code, 1, out)
        self.assertIn("no-dashes", out)

    def test_build_output_folders_are_checked(self):
        self.write("site/dist/index.html", "<p>Fast %s and cheap</p>" % EM)
        code, out = run(["check", os.path.join(self.tmp.name, "site"), "--config", os.devnull])
        self.assertEqual(code, 1, out)
        self.assertIn("dist", out)

    def test_quoted_source_is_the_sources_voice(self):
        path = self.write("page.html", '<blockquote>"The onboarding was seamless," said the ops lead.</blockquote>\n')
        code, out = run(["check", path, "--config", os.devnull])
        self.assertEqual(code, 0, out)

    def test_other_commands_refuse_file_names(self):
        path = self.write("page.html", CLEAN_PAGE)
        code, out = run(["rules", path, "--range", "HEAD..HEAD", "--config", os.devnull])
        self.assertEqual(code, 2, out)

    def test_runs_as_a_script(self):
        path = self.write("page.html", CLEAN_PAGE)
        res = subprocess.run([sys.executable, "-I", os.path.join(KIT, "proof.py"), "check", path,
                              "--config", os.devnull], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)


class GuardTest(unittest.TestCase):
    def test_editing_the_checks_needs_a_person(self):
        cfg = proof.load_config(None)
        for path in (".proof/proof.py", "engineering/proof-first/kit/proof.py",
                     "engineering/proof-first/kit/tests/test_proof.py",
                     "design/skills/visual-verify/scripts/proof.py", ".github/workflows/skill-tests.yml"):
            got = proof.guard_changes({path: "M"}, cfg)
            self.assertEqual([f.rule for f in got], ["one-way-door:checks"], path)
        self.assertEqual(proof.guard_changes({"engineering/proof-first/kit/proof.py": "A"}, cfg), [])


class ConfigTest(unittest.TestCase):
    def test_empty_config_means_defaults(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            fh.write("")
        self.addCleanup(os.unlink, fh.name)
        cfg = proof.load_config(fh.name)
        self.assertTrue(cfg["rules"]["dashes"])

    def test_broken_config_stops_instead_of_running_without_checks(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            fh.write("{not json")
        self.addCleanup(os.unlink, fh.name)
        with self.assertRaises(SystemExit):
            proof.load_config(fh.name)

    def test_user_config_can_turn_a_rule_off(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            fh.write('{"rules": {"slop_words": false}}')
        self.addCleanup(os.unlink, fh.name)
        cfg = proof.load_config(fh.name)
        self.assertFalse(cfg["rules"]["slop_words"])
        self.assertTrue(cfg["rules"]["dashes"])


def repo_root(start):
    here = start
    while here != os.path.dirname(here):
        if os.path.isdir(os.path.join(here, ".git")):
            return here
        here = os.path.dirname(here)
    return None


class CopiesInSyncTest(unittest.TestCase):
    """Every copy of the checker in this repo must be byte for byte the kit's."""
    COPIES = [".proof/proof.py", "design/skills/visual-verify/scripts/proof.py"]

    def test_no_ai_slop_lint_copies_match(self):
        root = repo_root(KIT)
        a = os.path.join(root or "", "documents/no-ai-slop/slop_lint.py")
        b = os.path.join(root or "", "documents/no-ai-slop/evals/slop_lint.py")
        if not root or not (os.path.exists(a) and os.path.exists(b)):
            self.skipTest("no-ai-slop lint not in this checkout")
        with open(a, "rb") as fa, open(b, "rb") as fb:
            self.assertEqual(fa.read(), fb.read(), "documents/no-ai-slop/evals/slop_lint.py must match slop_lint.py; the tests import the evals copy.")

    def test_showcase_kit_build_passes_the_gate(self):
        root = repo_root(KIT)
        kit = os.path.join(root or "", "design/skills/showcase-page/kit")
        if not root or not os.path.exists(os.path.join(kit, "build.py")):
            self.skipTest("showcase kit not in this checkout")
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            dst = os.path.join(tmp, "kit")
            shutil.copytree(kit, dst, ignore=shutil.ignore_patterns("dist"))
            res = subprocess.run([sys.executable, "build.py", "02"], cwd=dst, capture_output=True, text=True)
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
            code, out = run(["check", os.path.join(dst, "dist"), "--config", os.devnull])
            self.assertEqual(code, 0, "Pages built with the showcase kit must pass the gate the skills require:\n" + out)

    def test_copies_match_the_kit(self):
        root = repo_root(KIT)
        if not root:
            self.skipTest("not inside a git checkout")
        with open(os.path.join(KIT, "proof.py"), "rb") as fh:
            kit = fh.read()
        checked = 0
        for rel in self.COPIES:
            path = os.path.join(root, rel)
            if os.path.exists(path):
                with open(path, "rb") as fh:
                    self.assertEqual(fh.read(), kit, "%s differs from the kit's proof.py. Copy the kit's file over it." % rel)
                checked += 1
        if not checked:
            self.skipTest("no copies of the checker in this checkout")


if __name__ == "__main__":
    unittest.main()
