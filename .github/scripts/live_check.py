"""Live checks for this docs repository. Uses only the Python standard library.

1. server.json matches the latest active record for com.brandexa/mcp in the
   official MCP Registry (the record's `server` object, without the wrapper).
2. The public MCP server answers `initialize` and `tools/list`, and every tool
   in docs/tools.md is still listed.

Each request is tried at most 3 times with a short backoff. Exits non-zero on
any failure, so a scheduled run shows red and notifies the repository admins.
"""
import json
import re
import sys
import time
import urllib.error
import urllib.request

REGISTRY_NAME = "com.brandexa/mcp"
RECORD_URL = "https://registry.modelcontextprotocol.io/v0.1/servers/com.brandexa%2Fmcp/versions/latest"
MCP_URL = "https://mcp.brandexa.com/mcp"
UA = "brandexa-docs-live-check/1.0"
TRIES = 3
TIMEOUT = 20

failures = []


def fail(msg):
    failures.append(msg)
    print("FAIL: " + msg)


def request(url, body=None):
    headers = {"User-Agent": UA}
    data = None
    if body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
        headers["Accept"] = "application/json, text/event-stream"
    last = None
    for attempt in range(1, TRIES + 1):
        try:
            req = urllib.request.Request(url, data=data, headers=headers)
            with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
                return r.read().decode("utf-8")
        except (urllib.error.URLError, TimeoutError) as e:
            last = e
            if isinstance(e, urllib.error.HTTPError) and 400 <= e.code < 500 and e.code != 429:
                break
            time.sleep(5 * attempt)
    raise RuntimeError(f"{url}: {last}")


def rpc(method, params=None, rid=1):
    text = request(MCP_URL, {"jsonrpc": "2.0", "id": rid, "method": method, "params": params or {}})
    text = text.strip()
    if not text.startswith("{"):  # an SSE response: take the first data line
        m = re.search(r"^data: (\{.*\})$", text, re.M)
        if not m:
            raise RuntimeError(f"{method}: no JSON-RPC message in response")
        text = m.group(1)
    msg = json.loads(text)
    if "error" in msg:
        raise RuntimeError(f"{method}: {msg['error']}")
    return msg["result"]


# 1. Manifest parity
try:
    record = json.loads(request(RECORD_URL))
    upstream = record["server"]
    status = record.get("_meta", {}).get("io.modelcontextprotocol.registry/official", {}).get("status")
    local = json.load(open("server.json", encoding="utf-8"))
    if upstream.get("name") != REGISTRY_NAME:
        fail("registry record name is " + str(upstream.get("name")))
    if status != "active":
        fail(f"registry record status is {status}")
    if local != upstream:
        changed = sorted(k for k in set(local) | set(upstream) if local.get(k) != upstream.get(k))
        fail(f"server.json differs from registry {upstream.get('version')} in: {', '.join(changed)}. "
             "Copy the record's `server` object into server.json.")
    else:
        print(f"OK: server.json matches registry {upstream.get('version')}")
except Exception as e:  # noqa: BLE001
    fail(f"manifest parity: {e}")

# 2. MCP smoke test
try:
    init = rpc("initialize", {"protocolVersion": "2025-11-25", "capabilities": {},
                              "clientInfo": {"name": UA, "version": "1.0"}})
    version = init.get("serverInfo", {}).get("version")
    print(f"OK: initialize, server version {version}")
    tools = {t["name"] for t in rpc("tools/list", rid=2).get("tools", [])}
    documented = set(re.findall(r"^### `([a-z_]+)`$", open("docs/tools.md", encoding="utf-8").read(), re.M))
    missing = sorted(documented - tools)
    extra = sorted(tools - documented)
    if missing:
        fail("documented tools missing from the server: " + ", ".join(missing))
    if extra:
        fail("server tools not in docs/tools.md: " + ", ".join(extra))
    if not missing and not extra:
        print(f"OK: tools/list matches docs/tools.md ({len(tools)} tools)")
    try:
        local_version = json.load(open("server.json", encoding="utf-8")).get("version")
        if version and local_version and version != local_version:
            print(f"NOTE: live server {version}, server.json {local_version}")
    except Exception:  # noqa: BLE001
        pass
except Exception as e:  # noqa: BLE001
    fail(f"MCP smoke test: {e}")

if failures:
    print(f"\n{len(failures)} live check(s) failed.")
    sys.exit(1)
print("\nAll live checks passed.")
