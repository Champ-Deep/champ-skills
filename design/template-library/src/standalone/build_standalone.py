"""Build standalone pages (no shared kit) into examples/.

Each page in src/standalone/ is a whole HTML document. {{LOGO}} and
{{LOGO_FOOT}} become the transparent LakeB2B logo for light pages.
Fails on any em dash, en dash or section sign.
"""
import base64, pathlib, sys
here = pathlib.Path(__file__).resolve().parent
root = here.parent.parent
logo = base64.b64encode((here.parent / "logo" / "lake_light.png").read_bytes()).decode()
bad = ["\u2013", "\u2014", "\u00a7"]
for src in sorted(here.glob("*.html")):
    s = src.read_text()
    s = s.replace("{{LOGO}}", f'<img src="data:image/png;base64,{logo}" alt="LakeB2B" height="28">')
    s = s.replace("{{LOGO_FOOT}}", f'<img src="data:image/png;base64,{logo}" alt="LakeB2B" height="24">')
    if any(c in s for c in bad):
        sys.exit(f"{src.name}: dash or section sign found")
    (root / "examples" / src.name).write_text(s)
    print(src.name, len(s))
