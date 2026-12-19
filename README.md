# us-fda-recalls-510k-cli

Zero-dependency Python 3 CLI for the official **US openFDA API** — fetch live **Food, Drug, and Medical Device Recalls** plus **FDA 510(k) Medical Device Clearances** in JSON, CSV, or table format with **zero API keys** and **zero third-party packages**.

Built for healthcare compliance engineers, medtech founders, QA/RA teams, supply-chain analysts, and AI/MCP agent pipelines.

---

## Quick Start

Requires Python 3.8+ (standard library only — no `pip install` needed).

```bash
git clone https://github.com/toanbt09091997/us-fda-recalls-510k-cli.git
cd us-fda-recalls-510k-cli

# 1. Latest Class I US Food Recalls (table view)
python fda_cli.py --mode food-recalls --classification I --limit 5 --format table

# 2. Latest US Drug Recalls as JSON
python fda_cli.py --mode drug-recalls --limit 5 --format json

# 3. Latest FDA 510(k) Medical Device Clearances matching "imaging"
python fda_cli.py --mode 510k --query imaging --limit 5 --format table

# 4. Export Medical Device Recalls to CSV
python fda_cli.py --mode device-recalls --limit 25 --format csv --out device_recalls.csv
```

### Supported Modes
- `food-recalls` — `/food/enforcement.json`
- `drug-recalls` — `/drug/enforcement.json`
- `device-recalls` — `/device/enforcement.json`
- `510k` — `/device/510k.json` (Medical Device Clearances)

*(Optional: set `OPENFDA_API_KEY` env var if you need >240 requests/minute.)*

---

## Want Automated n8n Alerts, Cloud Scheduling & Multi-Source Regulatory Intelligence?

Upgrade from manual CLI queries to plug-and-play production workflows and managed cloud MCP pipelines:

- 📦 **[n8n Finance & Compliance Mega-Pack ($29)](https://toanbui4.gumroad.com/l/unyood)** — **10 zero-API-key n8n workflows** including automated **FDA Food/Drug Recalls**, **FDA 510(k) Clearances**, **ClinicalTrials.gov**, **SEC EDGAR**, **EU TED Tenders**, **US Federal Register**, and **OSV.dev CVEs** with Slack/Email/Webhook alerts.
- ⚡ **[B2B AI & n8n Automation Kit ($19)](https://toanbui4.gumroad.com/l/cpxos)** — 5 production n8n workflows + Claude/Cursor MCP configs + Python runner.
- 🔍 **[B2B Site X-Ray Chrome Extension ($15)](https://toanbui4.gumroad.com/l/fddzk)** — 1-click website tech stack, contacts & lead exporter (Manifest V3).
- ☁️ **[ClinicalTrials.gov Studies Monitor (Apify Cloud MCP Actor)](https://apify.com/toanbd_dev/clinicaltrials-gov-studies-monitor)** — Managed cloud scraping + coordinator contact extraction ready for Claude Desktop, Cursor & n8n.
- 🌐 **[Full Product Hub & Open-Source Catalog](https://toanbt09091997.github.io/)**

---

## License
MIT License — free for personal and commercial use.
