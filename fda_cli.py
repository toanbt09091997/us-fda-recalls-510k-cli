#!/usr/bin/env python3
"""
Zero-dependency CLI for the official U.S. FDA openFDA API:
- Food & Drug Enforcement Recalls (Class I / II / III)
- Medical Device 510(k) Premarket Clearances

No API key required (official open.fda.gov public endpoints).
"""

import argparse
import csv
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api.fda.gov"
UA = "us-fda-recalls-510k-cli/1.0 (https://toanbt09091997.github.io/)"


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        if e.code == 404:
            return {"results": [], "meta": {"results": {"total": 0}}}
        raise SystemExit(f"[ERR] openFDA HTTP {e.code}: {body[:300]}")
    except Exception as e:
        raise SystemExit(f"[ERR] Request failed: {e}")


def query_recalls(category: str, keyword: str, severity: str, limit: int) -> list[dict]:
    endpoint = f"{BASE}/{category}/enforcement.json"
    clauses = []
    if keyword:
        safe = keyword.replace('"', "").strip()
        clauses.append(f'(product_description:"{safe}"+OR+reason_for_recall:"{safe}"+OR+recalling_firm:"{safe}")')
    if severity:
        sev = severity.strip().upper()
        if sev in ("I", "II", "III"):
            sev = f"Class {sev}"
        elif not sev.startswith("CLASS "):
            sev = f"Class {sev}"
        else:
            sev = "Class " + sev.split()[-1]
        clauses.append(f'classification:"{sev}"')

    params = {"limit": str(min(max(limit, 1), 100)), "sort": "report_date:desc"}
    url = f"{endpoint}?{urllib.parse.urlencode(params)}"
    if clauses:
        search_expr = "+AND+".join(clauses)
        url += f"&search={urllib.parse.quote(search_expr, safe='+:()\"')}"

    data = fetch_json(url)
    out = []
    for r in data.get("results", []):
        out.append(
            {
                "category": category,
                "recall_number": r.get("recall_number", ""),
                "classification": r.get("classification", ""),
                "status": r.get("status", ""),
                "report_date": r.get("report_date", ""),
                "recalling_firm": r.get("recalling_firm", ""),
                "state": r.get("state", ""),
                "country": r.get("country", ""),
                "product_description": (r.get("product_description") or "")[:220],
                "reason_for_recall": (r.get("reason_for_recall") or "")[:240],
                "distribution_pattern": (r.get("distribution_pattern") or "")[:140],
            }
        )
    return out


def query_510k(keyword: str, applicant: str, limit: int) -> list[dict]:
    endpoint = f"{BASE}/device/510k.json"
    clauses = []
    if keyword:
        safe = keyword.replace('"', "").strip()
        clauses.append(f'(device_name:"{safe}"+OR+statement_or_summary:"{safe}")')
    if applicant:
        safe_app = applicant.replace('"', "").strip()
        clauses.append(f'applicant:"{safe_app}"')

    params = {"limit": str(min(max(limit, 1), 100)), "sort": "decision_date:desc"}
    url = f"{endpoint}?{urllib.parse.urlencode(params)}"
    if clauses:
        search_expr = "+AND+".join(clauses)
        url += f"&search={urllib.parse.quote(search_expr, safe='+:()\"')}"

    data = fetch_json(url)
    out = []
    for r in data.get("results", []):
        out.append(
            {
                "k_number": r.get("k_number", ""),
                "decision_date": r.get("decision_date", ""),
                "decision_description": r.get("decision_description", ""),
                "applicant": r.get("applicant", ""),
                "device_name": r.get("device_name", ""),
                "product_code": r.get("product_code", ""),
                "advisory_committee": r.get("advisory_committee_description", ""),
                "country_code": r.get("country_code", ""),
                "state": r.get("state", ""),
                "fda_url": f"https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID={r.get('k_number', '')}",
            }
        )
    return out


def write_output(rows: list[dict], fmt: str, out_path: str | None) -> None:
    if fmt == "json":
        text = json.dumps(rows, indent=2, ensure_ascii=False)
        if out_path:
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(text + "\n")
            print(f"[OK] Saved {len(rows)} records to {out_path}")
        else:
            print(text)
    elif fmt == "csv":
        if not rows:
            print("[INFO] 0 records returned.")
            return
        fields = list(rows[0].keys())
        if out_path:
            with open(out_path, "w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=fields)
                w.writeheader()
                w.writerows(rows)
            print(f"[OK] Saved {len(rows)} records to {out_path}")
        else:
            w = csv.DictWriter(sys.stdout, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Zero-dependency U.S. FDA openFDA Recalls & 510(k) Clearances CLI"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_rec = sub.add_parser("recalls", help="Query FDA Food, Drug, or Device Enforcement Recalls")
    p_rec.add_argument("--category", choices=["drug", "food", "device"], default="drug")
    p_rec.add_argument("--keyword", default="", help="Filter by product, reason, or recalling firm")
    p_rec.add_argument("--severity", default="", help="Filter by Class I, II, or III (e.g. I)")
    p_rec.add_argument("--limit", type=int, default=5, help="Max results (1-100)")
    p_rec.add_argument("--format", choices=["json", "csv"], default="json")
    p_rec.add_argument("--out", default=None, help="Optional output file path")

    p_510k = sub.add_parser("510k", help="Query FDA Medical Device 510(k) Premarket Clearances")
    p_510k.add_argument("--keyword", default="", help="Filter by device name (e.g. ultrasound, AI, catheter)")
    p_510k.add_argument("--applicant", default="", help="Filter by manufacturer / applicant name")
    p_510k.add_argument("--limit", type=int, default=5, help="Max results (1-100)")
    p_510k.add_argument("--format", choices=["json", "csv"], default="json")
    p_510k.add_argument("--out", default=None, help="Optional output file path")

    args = parser.parse_args()
    if args.cmd == "recalls":
        rows = query_recalls(args.category, args.keyword, args.severity, args.limit)
    else:
        rows = query_510k(args.keyword, args.applicant, args.limit)

    write_output(rows, args.format, args.out)


if __name__ == "__main__":
    main()
