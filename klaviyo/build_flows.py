"""Build the Mareva Skin Klaviyo flows (welcome, abandoned checkout, browse abandonment,
post-purchase, win-back) through the Klaviyo API, as DRAFTS.

Every email is created as a code template first, then each flow is created from a definition:
trigger -> time delay -> send email -> ... Nothing is set live and nothing is sent.

Usage
  python build_flows.py --dry-run      # writes the request bodies to out/ and calls nothing
  python build_flows.py                # creates templates + flows in your Klaviyo account

The API key is read from the KLAVIYO_API_KEY environment variable or a .env file next to this
script (see .env.example). It needs these scopes: flows:write, templates:write, lists:read,
metrics:read. The key is never printed or written anywhere.
"""
import argparse
import json
import os
import sys
import time
from pathlib import Path

import requests

from emails import EMAILS, render_html

API = "https://a.klaviyo.com/api"
REVISION = "2026-10-15"
HERE = Path(__file__).parent
OUT = HERE / "out"

# Flow plan: (flow name, trigger, steps). A step is ("wait", value, unit) or ("email", email key).
FLOWS = [
    ("Mareva Skin | Welcome Series", ("list", "Newsletter"),
     [("email", "welcome_1"), ("wait", 2, "days"), ("email", "welcome_2"), ("wait", 3, "days"), ("email", "welcome_3")]),
    ("Mareva Skin | Abandoned Checkout", ("metric", "Started Checkout"),
     [("wait", 1, "hours"), ("email", "checkout_1"), ("wait", 23, "hours"), ("email", "checkout_2"),
      ("wait", 1, "days"), ("email", "checkout_3")]),
    ("Mareva Skin | Browse Abandonment", ("metric", "Viewed Product"),
     [("wait", 4, "hours"), ("email", "browse_1")]),
    ("Mareva Skin | Post-purchase", ("metric", "Placed Order"),
     [("email", "post_1"), ("wait", 10, "days"), ("email", "post_2"), ("wait", 11, "days"), ("email", "post_3")]),
    ("Mareva Skin | Win-back", ("metric", "Placed Order"),
     [("wait", 60, "days"), ("email", "winback_1"), ("wait", 5, "days"), ("email", "winback_2")]),
]


def load_key():
    key = os.environ.get("KLAVIYO_API_KEY")
    env = HERE / ".env"
    if not key and env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("KLAVIYO_API_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        sys.exit("No KLAVIYO_API_KEY found. Copy .env.example to .env and paste your private key there.")
    return key


class Klaviyo:
    def __init__(self, key):
        self.s = requests.Session()
        self.s.headers.update({"Authorization": f"Klaviyo-API-Key {key}", "revision": REVISION,
                               "accept": "application/vnd.api+json", "content-type": "application/vnd.api+json"})

    def call(self, method, path, **kw):
        for attempt in range(5):
            r = self.s.request(method, path if path.startswith("http") else API + path, timeout=60, **kw)
            if r.status_code == 429:
                time.sleep(int(r.headers.get("Retry-After", 5)))
                continue
            if r.status_code >= 400:
                raise RuntimeError(f"{method} {path} -> {r.status_code}: {r.text[:800]}")
            return r.json() if r.text else {}
        raise RuntimeError(f"{method} {path}: still rate limited after retries")

    def all_pages(self, path):
        url, rows = path, []
        while url:
            j = self.call("GET", url)
            rows += j.get("data", [])
            url = (j.get("links") or {}).get("next")
        return rows

    def list_id(self, name):
        for row in self.all_pages("/lists"):
            if row["attributes"]["name"] == name:
                return row["id"]
        raise RuntimeError(f"List '{name}' not found. Create it in Klaviyo first.")

    def metric_ids(self):
        return {row["attributes"]["name"]: row["id"] for row in self.all_pages("/metrics")}

    def create_template(self, name, html):
        body = {"data": {"type": "template", "attributes": {"name": name, "editor_type": "CODE", "html": html}}}
        return self.call("POST", "/templates", data=json.dumps(body))["data"]["id"]

    def create_flow(self, body):
        return self.call("POST", "/flows", data=json.dumps(body))["data"]["id"]


def no_order_since_start(placed_order_id):
    """Profile filter: stop the flow once the person places an order (checked at every step)."""
    return {"condition_groups": [{"conditions": [{
        "type": "profile-metric", "metric_id": placed_order_id, "measurement": "count",
        "measurement_filter": {"type": "numeric", "operator": "equals", "value": 0},
        "timeframe_filter": {"type": "date", "operator": "flow-start"}}]}]}


def no_order_in_last(placed_order_id, days):
    """Email filter for win-back: only send if there was no order in the last N days."""
    return {"condition_groups": [{"conditions": [{
        "type": "profile-metric", "metric_id": placed_order_id, "measurement": "count",
        "measurement_filter": {"type": "numeric", "operator": "equals", "value": 0},
        "timeframe_filter": {"type": "date", "operator": "in-the-last", "unit": "day", "quantity": days}}]}]}


def flow_body(name, trigger, steps, template_ids, ids, placed_order):
    actions = []
    for n, step in enumerate(steps, 1):
        tid = f"a{n}"
        if step[0] == "wait":
            actions.append({"temporary_id": tid, "type": "time-delay",
                            "data": {"unit": step[2], "value": step[1], "timezone": "profile"}})
        else:
            e = EMAILS[step[1]]
            msg = {"name": e["subject"], "from_label": "Mareva Skin", "subject_line": e["subject"],
                   "preview_text": e["preview"], "template_id": template_ids[step[1]],
                   "smart_sending_enabled": True, "transactional": False}
            if step[1].startswith("winback"):
                msg["additional_filters"] = no_order_in_last(placed_order, 59 if step[1] == "winback_1" else 64)
            actions.append({"temporary_id": tid, "type": "send-email", "data": {"message": msg, "status": "draft"}})
    for i, a in enumerate(actions):
        a["links"] = {"next": actions[i + 1]["temporary_id"] if i + 1 < len(actions) else None}
    kind, ref = trigger
    definition = {"triggers": [{"type": kind, "id": ids[ref]}], "actions": actions,
                  "entry_action_id": actions[0]["temporary_id"]}
    # Welcome, checkout and browse flows stop as soon as the person buys.
    # Post-purchase and win-back are for buyers, so they get no such filter.
    if any(w in name for w in ("Welcome", "Checkout", "Browse")):
        definition["profile_filter"] = no_order_since_start(placed_order)
    return {"data": {"type": "flow", "attributes": {"name": name, "definition": definition}}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="write request bodies to out/ without calling the API")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)

    if args.dry_run:
        ids = {"Newsletter": "LIST_ID", "Started Checkout": "STARTED_CHECKOUT_ID",
               "Viewed Product": "VIEWED_PRODUCT_ID", "Placed Order": "PLACED_ORDER_ID"}
        template_ids = {k: f"TEMPLATE_{k.upper()}" for k in EMAILS}
        for k, e in EMAILS.items():
            (OUT / f"email-{k}.html").write_text(render_html(e), encoding="utf-8")
    else:
        kv = Klaviyo(load_key())
        metrics = kv.metric_ids()
        missing = [m for m in ("Started Checkout", "Viewed Product", "Placed Order") if m not in metrics]
        if missing:
            sys.exit(f"These metrics are not in the account yet: {missing}. Check the Shopify integration is synced.")
        ids = {"Newsletter": kv.list_id("Newsletter"), **{m: metrics[m] for m in ("Started Checkout", "Viewed Product", "Placed Order")}}
        template_ids = {}
        for k, e in EMAILS.items():
            template_ids[k] = kv.create_template(f"Mareva Skin | {k} | {e['subject']}", render_html(e))
            print(f"template {k}: {template_ids[k]}")

    for name, trigger, steps in FLOWS:
        body = flow_body(name, trigger, steps, template_ids, ids, ids["Placed Order"])
        slug = name.split("| ")[1].lower().replace(" ", "-")
        (OUT / f"flow-{slug}.json").write_text(json.dumps(body, indent=2), encoding="utf-8")
        if args.dry_run:
            print(f"[dry run] {name}: {len(steps)} steps -> out/flow-{slug}.json")
        else:
            fid = kv.create_flow(body)
            print(f"flow created (draft): {name} -> https://www.klaviyo.com/flow/{fid}/edit")
            time.sleep(1.2)  # create_flow burst limit is 1 per second


if __name__ == "__main__":
    main()
