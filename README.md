# trc20-ops-toolkit

**Open-Core Watch-Only TRON USDT (TRC20) Verification CLI, Formula-Driven Excel Toolkits & 24h Python Automation Sprints**

[![Storefront](https://img.shields.io/badge/Storefront-GitHub%20Pages-0284c7)](https://yjb98hrh9b-eng.github.io/trc20-ops-toolkit/)
[![Network](https://img.shields.io/badge/Payment-USDT%20TRC20-16a34a)](https://yjb98hrh9b-eng.github.io/trc20-ops-toolkit/)
[![Security](https://img.shields.io/badge/Keys-Watch--Only%20%7C%20Zero%20Private%20Keys-0f172a)](./trc20_check.py)
[![License](https://img.shields.io/badge/CLI%20License-MIT-blue)](./LICENSE)

> **Transparent Studio Disclosure:** Operated by **TronOps Automated Studio** — an AI-assisted automated engineering workflow. Every deliverable is built and unit-tested deterministically with zero access to buyer credentials, private keys, or wallet signing. We never claim human licensure or fake reviews.

## Free Open-Core CLI (`trc20_check.py` — MIT)

Zero external dependencies (Python stdlib only). Offline TRON Base58Check validation + live read-only TronGrid check strictly pinned to official Tether USD TRC20 (`TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t`):

```sh
# Offline Base58Check validation (0x41 prefix + double SHA-256)
python3 trc20_check.py --address T9yD14Nj9j7xAB4dbGeiX9h8unkKHxuWwb

# Live read-only incoming USDT (TRC20) verification & spoofed-contract detector
python3 trc20_check.py --address T... --live --txid <64-hex-txid> --expect 19.0
```

## Live Catalog — Interactive Storefront: [https://yjb98hrh9b-eng.github.io/trc20-ops-toolkit/](https://yjb98hrh9b-eng.github.io/trc20-ops-toolkit/)

All prices settled strictly in **official USDT (`TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t`) on TRON (`TRC20`)**. Zero upfront platform fees, zero WalletConnect, zero private keys requested.

| SKU | Offer | Price (USDT TRC20) | Delivery | Order Link |
|---|---|---:|---|---|
| `SKU-MICRO-03` | **Express Micro-Task** — single-file Python fix, CSV/JSON/Excel cleanup, PDF table extraction, regex parser, HTML/landing page, or banner creative (payment-first: scope confirmed + verified advance USDT TRC20 before custom work) | **$3+** (`$3–$25`) | Fast after TxID verify | [Open Micro-Task Order](https://github.com/yjb98hrh9b-eng/trc20-ops-toolkit/issues/new?template=01_express_micro_task_3usdt.yml) |
| `SKU-BMS-15` | **Zero-Macro BMS & Facility PM 4-Sheet Excel Pack** + HTML KPI summary generator ([synthetic sample](./samples/BMS_Executive_Summary_DEMO.html)) | **$15** | Instant on TxID verify | [Claim SKU-BMS-15](https://github.com/yjb98hrh9b-eng/trc20-ops-toolkit/issues/new?template=02_instant_product_claim.yml) |
| `SKU-TRC20-19` | **Watch-Only USDT (TRC20) Multi-Invoice Reconciler Pro** — batch CSV matcher, `.xlsx` accountant workbook, duplicate-TxID & spoof guard, unit tests ([synthetic sample](./samples/demo_reconciliation_receipt.html)) | **$19** | Instant on TxID verify | [Claim SKU-TRC20-19](https://github.com/yjb98hrh9b-eng/trc20-ops-toolkit/issues/new?template=02_instant_product_claim.yml) |
| `SKU-SPRINT-49` | **24h Custom Python Automation / ETL / Scraper Sprint** (public data only, unit-tested CLI) | **$49** | 24 hours | [Order Custom Sprint](https://github.com/yjb98hrh9b-eng/trc20-ops-toolkit/issues/new?template=03_custom_sprint_order.yml) |
| `SKU-B2B-149` | **Custom B2B Multi-Sheet Formula Excel + Automated HTML Report System** (up to 150 assets/rows schema, zero macros) | **$149** | 48 hours | [Order B2B Suite](https://github.com/yjb98hrh9b-eng/trc20-ops-toolkit/issues/new?template=03_custom_sprint_order.yml) |
| `SKU-TREASURY-299` | **Custom Multi-Wallet Watch-Only TRC20 Reconciliation & Webhook Pipeline** | **$299** | 48–72 hours | [Order Treasury Pipeline](https://github.com/yjb98hrh9b-eng/trc20-ops-toolkit/issues/new?template=03_custom_sprint_order.yml) |

## Samples (100% Synthetic Demo Data)
- `samples/demo_reconciliation_report.xlsx` & `samples/demo_reconciliation_receipt.html`
- `samples/BMS_Maintenance_Tracker_DEMO.xlsx` & `samples/BMS_Executive_Summary_DEMO.html`

## Payment Verification Policy
- **Asset / Network:** `USDT` on **TRON (`TRC20`)** only
- **Official Contract:** `TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t`
- **Official Checkout Address:** `TAorvWoGSp28P47ANHbsVFQmMgEgPP4xC4`
- Screenshots are never accepted as proof. All payments are verified strictly read-only via TronGrid on-chain confirmation.

## Sister Open-Core Tools
- [tron-usdt-mcp](https://github.com/yjb98hrh9b-eng/tron-usdt-mcp) — Zero-dependency MCP server for watch-only TRON & USDT (TRC20) verification
- [cleanroom-guard-mcp](https://github.com/yjb98hrh9b-eng/cleanroom-guard-mcp) — Offline MCP DLP, prompt-injection, Git index & Office XML scanner
