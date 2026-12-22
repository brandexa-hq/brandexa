#!/usr/bin/env python3
"""Offline checks for this docs repository. Uses only the Python standard library
and never fetches URLs, so it is safe to run on pull requests."""
import json, os, re, sys, tomllib

ENDPOINT = "https://mcp.brandexa.com/mcp"
REGISTRY_NAME = "com.brandexa/mcp"
ALLOWED_EXT = {".md", ".json", ".toml", ".yml", ".yaml", ".png", ".svg", ".py", ""}
MAX_ASSET_BYTES = 1_000_000
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
errors = []

def fail(msg):
    errors.append(msg)

def files():
    for d, dirs, fs in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x != ".git"]
        for f in fs:
            yield os.path.relpath(os.path.join(d, f), ROOT)

all_files = sorted(files())

# 1. Allowed file types, no symlinks, asset size, unsafe SVG content.
for f in all_files:
    p = os.path.join(ROOT, f)
    ext = os.path.splitext(f)[1].lower()
    if os.path.islink(p):
        fail(f"{f}: symlinks are not allowed")
    if ext not in ALLOWED_EXT:
        fail(f"{f}: file type {ext!r} is not allowed")
    if f.startswith("assets/") and os.path.getsize(p) > MAX_ASSET_BYTES:
        fail(f"{f}: asset larger than {MAX_ASSET_BYTES} bytes")
    if ext == ".svg":
        s = open(p, encoding="utf-8").read()
        if re.search(r"<script|<foreignObject|<image|xlink:href|\bhref=|url\(|\son[a-z]+=", s, re.I):
            fail(f"{f}: SVG contains scripts or external references")

# 2. JSON and TOML parse.
for f in all_files:
    p = os.path.join(ROOT, f)
    try:
        if f.endswith(".json"):
            json.load(open(p, encoding="utf-8"))
        elif f.endswith(".toml"):
            tomllib.load(open(p, "rb"))
    except Exception as e:
        fail(f"{f}: does not parse ({e})")

# 3. Client examples point at the public endpoint with the right shape.
def load(f):
    return json.load(open(os.path.join(ROOT, f), encoding="utf-8"))
try:
    v = load("examples/vscode/mcp.json")["servers"]["brandexa"]
    if v != {"type": "http", "url": ENDPOINT}: fail("examples/vscode/mcp.json: unexpected brandexa entry")
    c = load("examples/claude-code/.mcp.json")["mcpServers"]["brandexa"]
    if c != {"type": "http", "url": ENDPOINT}: fail("examples/claude-code/.mcp.json: unexpected brandexa entry")
    cu = load("examples/cursor/mcp.json")["mcpServers"]["brandexa"]
    if cu != {"url": ENDPOINT}: fail("examples/cursor/mcp.json: unexpected brandexa entry")
    t = tomllib.load(open(os.path.join(ROOT, "examples/codex/config.toml"), "rb"))["mcp_servers"]["brandexa"]
    if t != {"url": ENDPOINT}: fail("examples/codex/config.toml: unexpected brandexa entry")
except (KeyError, FileNotFoundError, json.JSONDecodeError, tomllib.TOMLDecodeError) as e:
    fail(f"client examples: {e!r}")

# 4. server.json keeps the registry identity.
try:
    s = load("server.json")
    for k in ("$schema", "name", "description", "version", "remotes"):
        if k not in s: fail(f"server.json: missing {k}")
    if s.get("name") != REGISTRY_NAME: fail("server.json: name must be " + REGISTRY_NAME)
    if s.get("remotes") != [{"type": "streamable-http", "url": ENDPOINT}]:
        fail("server.json: remotes must be the single streamable-http endpoint")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(s.get("version", ""))): fail("server.json: version must be x.y.z")
    # The GitHub MCP Registry reads the repository from server.json. It points at this
    # public docs repository; the server source is not published.
    if s.get("repository") != {"url": "https://github.com/brandexa-hq/brandexa", "source": "github"}:
        fail("server.json: repository must be {url: https://github.com/brandexa-hq/brandexa, source: github}")
except FileNotFoundError:
    pass  # server.json is optional

# 5. No root-level client configs that silently configure a clone.
for f in (".mcp.json", ".vscode/mcp.json", ".cursor/mcp.json"):
    if os.path.exists(os.path.join(ROOT, f)):
        fail(f"{f}: client configs belong in examples/")

# 6. Relative Markdown links and anchors resolve.
def anchors(path):
    out = set()
    for line in open(path, encoding="utf-8"):
        m = re.match(r"#{1,6}\s+(.*)", line)
        if m:
            a = m.group(1).strip().lower()
            a = re.sub(r"[^\w\- ]", "", a).replace(" ", "-")
            out.add(a)
    return out
link_re = re.compile(r"\]\(([^)\s]+)\)|<img[^>]+src=\"([^\"]+)\"")
for f in all_files:
    if not f.endswith(".md") or f.startswith(".github/"):
        continue
    base = os.path.dirname(os.path.join(ROOT, f))
    for m in link_re.finditer(open(os.path.join(ROOT, f), encoding="utf-8").read()):
        target = m.group(1) or m.group(2)
        if re.match(r"[a-z]+:", target):
            continue
        path, _, frag = target.partition("#")
        full = os.path.normpath(os.path.join(base, path)) if path else os.path.join(ROOT, f)
        if not os.path.exists(full):
            fail(f"{f}: broken link {target}")
        elif frag and full.endswith(".md") and frag.lower() not in anchors(full):
            fail(f"{f}: missing anchor {target}")

# 7. Obvious secrets.
secret_re = re.compile(r"(gh[pousr]_[A-Za-z0-9]{30,}|sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|bx_(live|test)_[A-Za-z0-9]{16,})")
for f in all_files:
    if os.path.splitext(f)[1] in (".png",):
        continue
    if secret_re.search(open(os.path.join(ROOT, f), encoding="utf-8", errors="ignore").read()):
        fail(f"{f}: looks like it contains a secret")

if errors:
    print("Validation failed:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"Validation passed ({len(all_files)} files).")
