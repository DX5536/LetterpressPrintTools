"""PostToolUse hook: keep the graphify source copy in step with the repo.

After Claude edits a tool (.html) or doc (.md) at the repo root, copy it into
.graphify_src/ with the vendored libraries stripped, and flag the graph stale
(graphify-out/.needs_update). The re-extraction itself needs an LLM, so Claude
runs `/graphify --update` at the end of the fix (see CLAUDE.md).
Never fails the edit: any error is swallowed.
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / ".graphify_src"
FLAG = ROOT / "graphify-out" / ".needs_update"
# a library = a big script block with a licence header, or a minified UMD bundle
LIB = re.compile(r"@licstart|@license|Copyright \d{4}", re.I)
SCRIPT = re.compile(r"<script\b[^>]*>(.*?)</script>", re.S)


def strip(text):
    def one(m):
        body = m.group(1)
        if len(body) > 50000 and (LIB.search(body[:3000]) or body.lstrip().startswith("!function(t,e)")):
            return "<script>/* vendored library removed */</script>"
        return m.group(0)
    return SCRIPT.sub(one, text)


def mirror(f):
    text = f.read_text(encoding="utf-8")
    (SRC / f.name).write_text(strip(text) if f.suffix == ".html" else text, encoding="utf-8")


def main():
    data = json.load(sys.stdin)
    path = (data.get("tool_input") or {}).get("file_path") or ""
    f = pathlib.Path(path).resolve() if path else None
    if not f or f.parent != ROOT or f.suffix not in (".html", ".md") or not f.exists():
        return
    SRC.mkdir(exist_ok=True)
    if not any(SRC.iterdir()):  # first run: copy every tool and doc
        for g in list(ROOT.glob("*.html")) + list(ROOT.glob("*.md")):
            mirror(g)
    else:
        mirror(f)
    if FLAG.parent.exists():
        FLAG.write_text(f.name + "\n", encoding="utf-8") if not FLAG.exists() else FLAG.open("a", encoding="utf-8").write(f.name + "\n")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse",
          "additionalContext": f"graphify: {f.name} changed, graph is stale. When the fix is done, run /graphify --update."}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass

# self-check: a licensed big script is removed, a small app script stays
assert "removed" in strip("<script>/* @license x */" + "a" * 60000 + "</script>"), "graphify strip changed"
assert "app()" in strip("<script>app() // pdf.js</script>"), "graphify strip changed"
