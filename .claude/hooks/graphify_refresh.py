"""PostToolUse hook: keep the graphify source copy in step with the repo.

After Claude edits a tool (.html) or doc (.md) at the repo root, mirror it into .graphify_src/
and flag the graph stale (graphify-out/.needs_update). A tool is mirrored as <name>.js: only its
own inline scripts, at their original line numbers (everything else blanked), vendored libraries
dropped. Graphify parses .js with tree-sitter for free; only the .md docs need an LLM.
Never fails the edit: any error is swallowed.
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / ".graphify_src"
FLAG = ROOT / "graphify-out" / ".needs_update"
# a library = a big script block with a licence header, or a minified UMD bundle
LIB = re.compile(r"@licstart|@license|Copyright \d{4}", re.I)
SCRIPT = re.compile(r"(<script\b[^>]*>)(.*?)</script>", re.S | re.I)
NOT_JS = re.compile(r"type\s*=\s*['\"]?(?!text/javascript|module)[\w/+-]+", re.I)  # json, templates, shaders


def scripts_js(text):
    """The page's own JS, line-aligned with the .html so graph line numbers match the tool."""
    out, pos = [], 0
    for m in SCRIPT.finditer(text):
        out.append("\n" * text.count("\n", pos, m.start(2)))
        body = m.group(2)
        lib = len(body) > 50000 and (LIB.search(body[:3000]) or body.lstrip().startswith("!function(t,e)"))
        out.append("\n" * body.count("\n") if lib or NOT_JS.search(m.group(1)) else body)
        pos = m.end(2)
    out.append("\n" * text.count("\n", pos))
    return "".join(out)


def mirror(f):
    text = f.read_text(encoding="utf-8")
    if f.suffix == ".html":
        (SRC / (f.stem + ".js")).write_text(scripts_js(text), encoding="utf-8")
        (SRC / f.name).unlink(missing_ok=True)  # old full-page copy, extracted by the LLM
    else:
        (SRC / f.name).write_text(text, encoding="utf-8")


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
          "additionalContext": f"graphify: {f.name} changed, graph is stale. When the session's work is done, run /graphify --update."}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass

# self-check: app script kept on its own line, library and JSON blanked, line count unchanged
_t = "<p>\n<script>app()</script>\n<script>/* @license x */" + "a" * 60000 + "</script>\n<script type=\"application/json\">{}</script>\n"
_j = scripts_js(_t)
assert _j.splitlines()[1] == "app()" and "a" * 100 not in _j and "{}" not in _j and _j.count("\n") == _t.count("\n"), "graphify js mirror changed"
