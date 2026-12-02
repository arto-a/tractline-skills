#!/usr/bin/env python3
"""
Zero-dependency Python 3 example polling TractLine's immutable daily Before -> After diffs.
Optional: export TRACTLINE_API_KEY=tl_live_... for higher daily limits.
"""
import json
import os
import sys
import urllib.parse
import urllib.request


def main() -> None:
    state = sys.argv[1] if len(sys.argv) > 1 else ""
    params = {"limit": "10"}
    if state:
        params["state"] = state.upper()

    url = f"https://tractlinedata.com/v1/diffs?{urllib.parse.urlencode(params)}"
    headers = {"Accept": "application/json", "User-Agent": "TractLine-Python-Example/1.0"}
    api_key = os.environ.get("TRACTLINE_API_KEY", "").strip()
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    print(f"Total recorded diffs: {payload['total']} (showing {len(payload['diffs'])})\n")
    for diff in payload["diffs"]:
        changed = ", ".join(c["field"] for c in diff.get("changed_fields", []))
        print(f"- [{diff['change'].upper()}] {diff['item_key']} ({diff.get('observed_at', '')[:10]})")
        if diff.get("title"):
            print(f"  Title:   {diff['title']}")
        if changed:
            print(f"  Fields:  {changed}")
        print(f"  Dossier: {diff['citation']['dossier_url']}\n")


if __name__ == "__main__":
    main()
