#!/usr/bin/env python3
"""
us-fda-recalls-510k-cli — Zero-dependency Python CLI for official openFDA APIs.
Fetches live US FDA Food/Drug/Device Enforcement Recalls and Medical Device 510(k) Clearances.
No API key required (supports optional OPENFDA_API_KEY env var for higher limits).
"""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "https://api.fda.gov"
ENDPOINTS = {
    "food-recalls": "/food/enforcement.json",
    "drug-recalls": "/drug/enforcement.json",
    "device-recalls": "/device/enforcement.json",
    "510k": "/device/510k.json",
}


def fetch_openfda(mode: str, query: str = "", limit: int = 10, classification: str = ""):
    path = ENDPOINTS[mode]
    params = {"limit": str(max(1, min(limit, 100)))}

    search_terms = []
    if query:
        safe_q = query.replace('"', "").strip()
        if mode == "510k":
            search_terms.append(f'(device_name:"{safe_q}" OR applicant:"{safe_q}")')
        else:
            search_terms.append(
                f'(product_description:"{safe_q}" OR reason_for_recall:"{safe_q}" OR recalling_firm:"{safe_q}")'
            )

    if classification and mode != "510k":
        cls_norm = classification.strip()
        if cls_norm in ("1", "I", "Class I"):
            cls_norm = "Class I"
        elif cls_norm in ("2", "II", "Class II"):
            cls_norm = "Class II"
        elif cls_norm in ("3", "III", "Class III"):
            cls_norm = "Class III"
        search_terms.append(f'classification:"{cls_norm}"')

    if search_terms:
        params["search"] = " AND ".join(search_terms)

    if mode == "510k":
        params["sort"] = "decision_date:desc"
    else:
        params["sort"] = "report_date:desc"

    api_key = os.environ.get("OPENFDA_API_KEY", "").strip()
    if api_key:
        params["api_key"] = api_key

    url = f"{BASE_URL}{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "us-fda-recalls-510k-cli/1.0 (+https://github.com/toanbt09091997/us-fda-recalls-510k-cli)",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_body = e.read().decode("utf-8", errors="replace")
        if e.code == 404:
            return []
        raise RuntimeError(f"openFDA HTTP {e.code}: {err_body[:300]}") from e

    rows = []
    for item in data.get("results", []):
        if mode == "510k":
            rows.append(
                {
                    "k_number": item.get("k_number", ""),
                    "decision_date": item.get("decision_date", ""),
                    "applicant": item.get("applicant", ""),
                    "device_name": item.get("device_name", ""),
                    "decision_description": item.get("decision_description", ""),
                    "product_code": item.get("product_code", ""),
                    "advisory_committee": item.get("advisory_committee_description", ""),
                    "clearance_type": item.get("clearance_type", ""),
                }
            )
        else:
            rows.append(
                {
                    "recall_number": item.get("recall_number", ""),
                    "report_date": item.get("report_date", ""),
                    "classification": item.get("classification", ""),
                    "status": item.get("status", ""),
                    "recalling_firm": item.get("recalling_firm", ""),
                    "state": item.get("state", ""),
                    "country": item.get("country", ""),
                    "reason_for_recall": (item.get("reason_for_recall", "") or "")[:240],
                    "product_description": (item.get("product_description", "") or "")[:200],
                }
            )
    return rows


def main():
    parser = argparse.ArgumentParser(
        description="Zero-dependency US openFDA Recalls & 510(k) Medical Device Clearances CLI."
    )
    parser.add_argument(
        "--mode",
        choices=list(ENDPOINTS.keys()),
        default="food-recalls",
        help="openFDA dataset to query (default: food-recalls)",
    )
    parser.add_argument("--query", default="", help="Optional keyword filter (firm, device, or recall reason)")
    parser.add_argument("--classification", default="", help="Optional recall class filter: I, II, or III")
    parser.add_argument("--limit", type=int, default=5, help="Max results 1-100 (default: 5)")
    parser.add_argument("--format", choices=["json", "csv", "table"], default="json", help="Output format")
    parser.add_argument("--out", default="", help="Optional output file path")
    args = parser.parse_args()

    rows = fetch_openfda(args.mode, args.query, args.limit, args.classification)

    if args.format == "json":
        output = json.dumps({"mode": args.mode, "count": len(rows), "results": rows}, indent=2, ensure_ascii=False)
    elif args.format == "csv":
        if not rows:
            output = ""
        else:
            from io import StringIO

            buf = StringIO()
            writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
            output = buf.getvalue()
    else:
        lines = []
        for idx, r in enumerate(rows, 1):
            if args.mode == "510k":
                lines.append(f"{idx}. [{r['decision_date']}] {r['k_number']} | {r['applicant']} — {r['device_name']}")
            else:
                lines.append(
                    f"{idx}. [{r['report_date']}] {r['classification']} | {r['recalling_firm']} ({r['state']}) — {r['reason_for_recall'][:110]}"
                )
        output = "\n".join(lines) if lines else "No matching openFDA records found."

    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Saved {len(rows)} records to {args.out}")
    else:
        print(output)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
