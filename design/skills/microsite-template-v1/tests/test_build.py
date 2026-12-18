"""Build tests for microsite template v1. Run: python3 -m pytest design/skills/microsite-template-v1/tests"""
import copy, hashlib, json, pathlib, re, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build  # noqa: E402

EXAMPLE = ROOT / "examples" / "prepackagelists"
# sha256 of the approved prepackagelists build: version B (picked 18 Dec 2026) plus his same-day changes
# (globe second fold, request form fourth fold, "Ready to launch. Built for you." positioning).
# If you change template.html on purpose, rebuild, look at it, and update this hash.
GOLDEN = "a5c38936074b14a1413f33d2c31e7e7f473004e28c7e8a2923e5d4920cc96dab"


def test_example_matches_approved_build():
    out = build.build(EXAMPLE)
    assert hashlib.sha256(out.encode()).hexdigest() == GOLDEN


def test_every_list_is_a_real_link_and_counted():
    site = json.loads((EXAMPLE / "site.json").read_text())
    out = build.build(EXAMPLE)
    for g in site["groups"]:
        for name, path, _ in g["lists"]:
            assert f'href="{site["base_url"]}{path}"' in out, name
    n = sum(len(g["lists"]) for g in site["groups"])
    assert f'"numberOfItems": {n}' in out


def test_house_rules_in_output():
    out = build.build(EXAMPLE)
    assert "\u2014" not in out and "\u2013" not in out and "\u00a7" not in out
    assert not re.search(r"{{[A-Z0-9_]+}}", out)
    assert "data-open-check" in out and 'id="checkDlg"' in out  # check opens from the hero
    assert 'id="globe"' in out and 'id="bf"' in out  # globe fold and request form


def test_pin_with_unknown_list_stops_build(tmp_path):
    site = json.loads((EXAMPLE / "site.json").read_text())
    site["globe_pins"][0]["lists"] = ["A list we do not sell"]
    shutil.copy(EXAMPLE / "logo.png", tmp_path / "logo.png")
    (tmp_path / "site.json").write_text(json.dumps(site))
    try:
        build.build(tmp_path)
    except SystemExit as e:
        assert "not a list in groups" in str(e)
    else:
        raise AssertionError("build should stop on a pin naming an unknown list")


def test_other_site_with_four_groups(tmp_path):
    site = json.loads((EXAMPLE / "site.json").read_text())
    s = copy.deepcopy(site)
    s["base_url"] = "https://www.example.com"
    s["groups"] = s["groups"][:4]
    s["copy"]["wordmark"] = "EXAMPLE"
    shutil.copy(EXAMPLE / "logo.png", tmp_path / "logo.png")
    s["globe_pins"] = [{"name": "Germany", "lat": 51.0, "lon": 10.0, "lists": ["EU B2B List"]},
                       {"name": "France", "lat": 46.5, "lon": 2.5, "lists": ["EU B2C List"]}]
    (tmp_path / "site.json").write_text(json.dumps(s))
    out = build.build(tmp_path)
    assert out.count('<article class="pn') == 4 and out.count('class="lpk"') == 12
    assert out.count('<button class="box"') == 12


def test_dash_in_copy_stops_build(tmp_path):
    site = json.loads((EXAMPLE / "site.json").read_text())
    site["copy"]["build_sub"] = "Ask today \u2014 now"
    shutil.copy(EXAMPLE / "logo.png", tmp_path / "logo.png")
    (tmp_path / "site.json").write_text(json.dumps(site))
    try:
        build.build(tmp_path)
    except SystemExit as e:
        assert "em dash" in str(e)
    else:
        raise AssertionError("build should stop on an em dash")
