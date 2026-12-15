#!/usr/bin/env python3
"""Linkroom Muse general job queue API client.

Uses the registered custom.linkroom-muse-queue credential via a surrogate
from dynamic_credentials.py. The real token is never in this file.
Requests go through the Tailscale tunnel proxy (HTTPS_PROXY port 3130)
because g3s.tail90538e.ts.net is only reachable on the user's tailnet.

Only two fixed URLs are ever called (no query strings), so the work runs
under the same approvals every round:
  GET  /api/muse/queue
  POST /api/muse/results
"""
import json
import os
import sys
import urllib.error
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_response_body

BASE = "https://g3s.tail90538e.ts.net"
HOSTS = ["g3s.tail90538e.ts.net"]
CONNECTOR = "custom.linkroom-muse-queue"
QUEUE_PATH = "/api/muse/queue"
RESULTS_PATH = "/api/muse/results"
MAX_BODY_BYTES = 262144


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def _opener():
    https_proxy = os.environ.get("HTTPS_PROXY", "")
    if ":" not in https_proxy:
        return urllib.request.build_opener(NoRedirect())
    tunnel = https_proxy.rsplit(":", 1)[0] + ":3130"
    return urllib.request.build_opener(
        NoRedirect(),
        urllib.request.ProxyHandler({"http": tunnel, "https": tunnel}),
    )


def _request(method, path, body=None, extra_headers=None):
    data = None
    if body is not None:
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        if len(data) > MAX_BODY_BYTES:
            raise ValueError(f"results body is {len(data)} bytes, limit {MAX_BODY_BYTES}; send fewer jobs")
    req = urllib.request.Request(BASE + path, data=data, method=method)
    if body is not None:
        req.add_header("Content-Type", "application/json")
    for name, value in (extra_headers or {}).items():
        req.add_header(name, value)
    add_surrogate_to_request(req, CONNECTOR, allowed_hosts=HOSTS)
    try:
        with _opener().open(req, timeout=60) as resp:
            raw = read_response_body(resp)
            return resp.status, json.loads(raw.decode("utf-8")) if raw else {}
    except urllib.error.HTTPError as exc:
        raw = exc.read() or b""
        try:
            payload = json.loads(raw.decode("utf-8")) if raw else {}
        except ValueError:
            payload = {"raw": raw[:300].decode("utf-8", "replace")}
        return exc.code, payload


def main(argv):
    if len(argv) < 2:
        print("usage: linkroom_muse_queue.py queue | peek | results <json-file>", file=sys.stderr)
        return 2
    cmd = argv[1]
    try:
        if cmd == "queue":
            # Long polling: when the queue is empty the server waits up to
            # 25 seconds and returns a job that arrives in that window.
            status, payload = _request("GET", QUEUE_PATH, extra_headers={"X-Linkroom-Wait": "25"})
        elif cmd == "peek":
            # Status only: does not take jobs and leaves no request record.
            status, payload = _request("GET", QUEUE_PATH, extra_headers={"X-Linkroom-Peek": "1"})
        elif cmd == "results":
            if len(argv) < 3:
                print("results needs a JSON body file", file=sys.stderr)
                return 2
            with open(argv[2], "r", encoding="utf-8") as f:
                body = json.load(f)
            results = body.get("results") if isinstance(body, dict) else None
            if not isinstance(results, list) or not results:
                raise ValueError("results must be a non-empty list")
            if len(results) > 40:
                raise ValueError(f"results has {len(results)} jobs, limit 40; leave the rest for a later round")
            status, payload = _request("POST", RESULTS_PATH, body)
        else:
            print(f"unknown command: {cmd}", file=sys.stderr)
            return 2
    except Exception as exc:  # noqa: BLE001 - surface the failure plainly
        print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps({"http_status": status, "body": payload}, ensure_ascii=False))
    return 0 if status == 200 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
