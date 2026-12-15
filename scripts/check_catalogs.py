"""CI gate: validate every shipped catalog.

Checks
------
1. msgfmt --check passes (syntax, plural forms, format-string consistency).
2. No msgstr introduces a {placeholder} absent from its msgid (crash risk:
   frappe._() output goes straight into str.format()).
3. No HTML-entity artifacts (&#39; etc.) in msgstr that aren't in msgid, and the
   msgstr keeps the msgid's HTML tags and class/style/href/target/src values.
4. Tanween fath sits on the letter before the alef (يومًا, not يوماً).
5. CSV bundles have no header row and no empty msgid/msgstr.
6. Source catalogs (locale/source/) contain no obsolete (#~) entries.
   build_overlay.py skips them, so an in-place `msgmerge -U` against a POT
   would silently drop every per-DocType context and fixture label.

Read-only: it runs msgfmt and reads the catalogs, and never writes to them.
"""

import csv
import re
import subprocess
import sys
from pathlib import Path

from babel.messages.pofile import read_po

BRACE = re.compile(r"\{[^{}]*\}")
ENT = re.compile(r"&(#39|quot|amp|lt|gt|#x27);")
# Alef followed by fathatan: the tanween belongs on the letter before the alef.
ALEF_TANWEEN = "\u0627\u064b"
ROOT = Path(__file__).resolve().parent.parent / "arabic_translations" / "locale"
SOURCE = ROOT / "source"

# Entries whose msgstr legitimately differs in braces (code samples etc.)
PLACEHOLDER_WHITELIST = {
	"<h3>Print Format Help</h3>",  # prefix match, see below
	"Set the filters here. For example:",
	"Only values between [0,1) are allowed.",
	"Special Characters except",  # literal {{ }} escapes, Arabic conjunction differs
	"{0} is missing an opening {{",  # literal {{ }} escapes around translated words
}

TAG = re.compile(r"<\s*(/?)\s*([a-zA-Z][a-zA-Z0-9]*)((?:[^<>\"']|\"[^\"]*\"|'[^']*')*)>")
ATTR = re.compile(r"""\b(class|style|href|target|src)\s*=\s*("[^"]*"|'[^']*')""")


def markup_problem(sid: str, st: str) -> str | None:
	"""Return why the msgstr's HTML differs from the msgid's, or None.

	Tags must open and close the same way, and class/style/href/target/src
	values must be copied verbatim: a translated class or an Arabic ';' inside
	a style breaks the page.
	"""
	def tags(s):
		return sorted((c, n.lower()) for c, n, _ in TAG.findall(s))

	if tags(sid) != tags(st):
		return "HTML tags differ"
	if sorted(ATTR.findall(sid)) != sorted(ATTR.findall(st)):
		return "HTML attributes differ"
	return None


failures = 0


def fail(msg):
	global failures
	failures += 1
	print(f"FAIL: {msg}")


def whitelisted(sid: str) -> bool:
	return any(sid.startswith(w) for w in PLACEHOLDER_WHITELIST)


def check_po(path: Path):
	r = subprocess.run(["msgfmt", "--check", "-o", "/dev/null", str(path)], capture_output=True, text=True)
	if r.returncode != 0:
		fail(f"{path}: msgfmt --check\n{r.stderr.strip()}")

	with path.open(encoding="utf-8") as fh:
		cat = read_po(fh)
	if SOURCE in path.parents and cat.obsolete:
		fail(
			f"{path}: {len(cat.obsolete)} obsolete (#~) entries. build_overlay.py skips them, so they "
			"never ship. This usually means `msgmerge -U` ran on the source, which also obsoletes the "
			"per-DocType contexts and fixture labels. Restore the file from git and use "
			"scripts/extract_todo.py instead (see scripts/README_locale.md)."
		)
	for m in cat:
		if not m.id or not m.string:
			continue
		sid = m.id if isinstance(m.id, str) else m.id[0]
		strs = [m.string] if isinstance(m.string, str) else list(m.string)
		want = set(BRACE.findall(sid))
		for st in strs:
			if not st:
				continue
			extra = set(BRACE.findall(st)) - want
			if extra and not whitelisted(sid):
				fail(f"{path}: extra placeholder(s) {extra} in msgstr for: {sid[:80]!r}")
			if ENT.search(st) and not ENT.search(sid):
				fail(f"{path}: HTML entity artifact in msgstr for: {sid[:80]!r}")
			if ALEF_TANWEEN in st:
				fail(f"{path}: tanween on the alef (write \u064b\u0627, e.g. يومًا) in msgstr for: {sid[:80]!r}")
			if TAG.search(sid):
				problem = markup_problem(sid, st)
				if problem:
					fail(f"{path}: {problem} in msgstr for: {sid[:80]!r}")


def check_csv(path: Path):
	with path.open(encoding="utf-8", newline="") as fh:
		rows = list(csv.reader(fh))
	if rows and rows[0][:2] == ["msgid", "msgstr"]:
		fail(f"{path}: header row present (Frappe would load it as a translation)")
	for i, row in enumerate(rows, 1):
		if len(row) < 2 or not row[0].strip() or not row[1].strip():
			fail(f"{path}:{i}: empty msgid/msgstr")
			break
		want = set(BRACE.findall(row[0]))
		extra = set(BRACE.findall(row[1])) - want
		if extra and not whitelisted(row[0]):
			fail(f"{path}:{i}: extra placeholder(s) {extra} for: {row[0][:80]!r}")


def main():
	pos = sorted(ROOT.rglob("*.po"))
	csvs = sorted(ROOT.rglob("*.csv"))
	print(f"Checking {len(pos)} PO and {len(csvs)} CSV catalog(s)...")
	for p in pos:
		check_po(p)
	for c in csvs:
		check_csv(c)
	if failures:
		print(f"\n{failures} failure(s).")
		sys.exit(1)
	print("All catalogs clean.")


if __name__ == "__main__":
	main()
