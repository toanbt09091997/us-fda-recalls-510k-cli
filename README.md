# U.S. FDA Recalls & 510(k) Clearances CLI (`us-fda-recalls-510k-cli`)

Zero-dependency Python 3 CLI for querying the official **U.S. FDA openFDA API** (`api.fda.gov`) — monitor **Class I / II / III Drug, Food & Medical Device Recalls** and **FDA 510(k) Premarket Clearances** with **no API key and no `pip install` required**.

> 🌐 **Need automated Slack/Email/CRM alerts or scheduled n8n pipelines?**
> - ⚡ **[n8n Finance & Compliance Mega-Pack ($29)](https://toanbui4.gumroad.com/l/unyood)** — Includes plug-and-play **FDA Recalls + FDA 510(k) + SEC EDGAR + EU TED + ClinicalTrials** zero-API-key n8n workflows!
> - 🧬 **[ClinicalTrials.gov Studies Monitor (Apify MCP Actor)](https://apify.com/toanbd_dev/clinicaltrials-gov-studies-monitor)** — Pair FDA clearances with recruiting clinical trial pipelines & site contacts.
> - 🏪 **[Browse Full B2B & Compliance Tool Hub →](https://toanbt09091997.github.io/)**

---

## ✨ Features

- **100% Zero Dependencies:** Pure Python 3 standard library (`urllib`, `json`, `csv`).
- **Official U.S. Government Data:** Directly queries `api.fda.gov/drug/enforcement.json`, `food/enforcement.json`, `device/enforcement.json`, and `device/510k.json`.
- **Class I / II / III Severity Filtering:** Instantly isolate urgent life-safety Class I recalls.
- **Direct FDA 510(k) Verification Links:** Auto-generates official `accessdata.fda.gov` clearance URLs.
- **JSON & CSV Export:** Pipe directly into AI agents, spreadsheets, Slack webhooks, or compliance databases.

---

## 🚀 Quick Start

```bash
git clone https://github.com/toanbt09091997/us-fda-recalls-510k-cli.git
cd us-fda-recalls-510k-cli
```

### 1. Monitor Latest Class I Drug Recalls
```bash
python fda_cli.py recalls --category drug --severity I --limit 5
```

### 2. Monitor Food Recalls by Keyword (Export to CSV)
```bash
python fda_cli.py recalls --category food --keyword listeria --limit 10 --format csv --out food_recalls.csv
```

### 3. Track New Medical Device 510(k) Clearances (e.g., AI / Imaging / Ultrasound)
```bash
python fda_cli.py 510k --keyword imaging --limit 5
```

### 4. Track a Competitor's 510(k) Filings
```bash
python fda_cli.py 510k --applicant "Medtronic" --limit 5
```

---

## 🤖 Automate FDA & Regulatory Monitoring Without Code

Want scheduled daily alerts, Slack notifications, Google Sheets sync, and AI summarization across **10 official government & regulatory APIs**?

| Resource | What You Get | Link |
| :--- | :--- | :--- |
| **n8n Finance & Compliance Mega-Pack** | 10 Zero-API-Key n8n workflows (FDA Recalls, FDA 510(k), SEC EDGAR, EU TED Tenders, Federal Register, ClinicalTrials, OSV.dev CVEs & more) | [Get on Gumroad ($29) →](https://toanbui4.gumroad.com/l/unyood) |
| **B2B AI & n8n Automation Kit** | 5 n8n workflows + Claude/Cursor MCP config + Python CLI | [Get on Gumroad ($19) →](https://toanbui4.gumroad.com/l/cpxos) |
| **B2B Site X-Ray (Chrome Extension)** | 1-click website tech stack, contacts & CSV lead export | [Get on Gumroad ($15) →](https://toanbui4.gumroad.com/l/fddzk) |
| **Managed Apify MCP Actors** | Cloud-hosted SEC EDGAR, ClinicalTrials, B2B Domain Enricher & GitHub/HN Signals | [Explore on Apify →](https://apify.com/toanbd_dev) |

---

## 📄 License

MIT License — free for commercial and internal compliance use. Data sourced from public U.S. FDA openFDA endpoints (not affiliated with or endorsed by the FDA).
