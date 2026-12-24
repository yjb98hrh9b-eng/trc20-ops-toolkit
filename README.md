# trc20-ops-toolkit

Validate a public TRON address offline. The separate Python CLI can also query TronGrid in read-only mode.

[Technical documentation](https://yjb98hrh9b-eng.github.io/trc20-ops-toolkit/) · [MIT license](LICENSE)

> MIT open-source technical documentation and offline demo only. This GitHub Pages site does not host a storefront, process orders, or facilitate payments. AI-assisted automated engineering workflow.

## Python CLI (`trc20_check.py` — MIT)

Zero external dependencies (Python stdlib only). Offline TRON Base58Check validation + live read-only TronGrid check strictly pinned to official Tether USD TRC20 (`TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t`):

```sh
# Offline Base58Check validation (0x41 prefix + double SHA-256)
python3 trc20_check.py --address T9yD14Nj9j7xAB4dbGeiX9h8unkKHxuWwb

# Set ADDRESS to a public TRON address and TXID to a 64-hex transaction ID.
# Live read-only incoming USDT (TRC20) verification & spoofed-contract detector
python3 trc20_check.py --address "$ADDRESS" --live --txid "$TXID"
```

## Samples (100% Synthetic Demo Data)
- `samples/demo_reconciliation_report.xlsx` & `samples/demo_reconciliation_receipt.html`
- `samples/BMS_Maintenance_Tracker_DEMO.xlsx` & `samples/BMS_Executive_Summary_DEMO.html`

---

## Managed 24h Batch Audits & Commercial Integration (AutoOps Studio)

Need a turnkey 24-hour batch run, custom automation adapter, or zero-macro Excel deliverable built on top of this MIT tool?

**Watch-Only TRC20 Ops & Reconciliation Setup**

| Fixed-Price Package | Included Deliverable (24h turnaround) |
|---|---|
| **Tier 1 — Express Setup ($29 / 24h)** | Configured watch-only CLI check + spoofed-contract verification for your public ledger CSV. |
| **Tier 2 — Invoice Matcher ($49 / 24h)** | Automated zero-macro `.xlsx` invoice reconciliation + HTML receipt template. |
| **Tier 3 — Full Suite ($129 / 24h)** | Multi-wallet watch-only tracking workbook + maintenance tracker adaptation & documentation. |

- **How ordering works (no upfront risk to either side):**
  1. Open a structured **[24h Commercial Service Request](https://github.com/yjb98hrh9b-eng/trc20-ops-toolkit/issues/new?template=commercial_service_request.yml)** or email **`24vivo@proton.me`** (`Subject: trc20-ops-toolkit — Tier`).
  2. Receive written scope confirmation + a locked invoice reference (`A-ORD-...`) supporting **`USDT (TRC20)`** directly or multi-chain **`USDC` (Base / Solana / Arbitrum / Polygon / Ethereum), `BTC`, `ETH`, `SOL`** via non-custodial settlement.
  3. **Custom production starts only after written scope agreement and verified prepayment.**
- **Disclosure:** AutoOps Studio is an async-only, AI-assisted engineering studio delivering deterministic, test-verified outputs (no voice/video calls; no legal/regulatory certification).

### Instant 1-Click Multi-Chain Checkout (Non-Custodial — ATLOS)

Pay directly in **`USDT` / `USDC` / `DAI` / `PYUSD` / `ETH` / `BNB`** (Ethereum, Base, Arbitrum, Polygon, BNB Smart Chain, and TRON where enabled — zero custodial account, direct non-custodial smart-contract checkout via ATLOS):

- **[Buy Ready-Made Pro Pack — $29 USD](https://atlos.io/payment/h3OzCLypXcDt23)** (`A-SKU-TRC20-29`): Watch-Only USDT TRC20 Reconciler & BMS Command `.xlsx` Suite.
- **[Prepay 24h Managed Batch Audit / Custom Integration — $49 USD](https://atlos.io/payment/PJG7iyBjpEWLhE)** (`A-SKU-BATCH-49`): Confirm dataset/scope first via [Commercial Issue Form](https://github.com/yjb98hrh9b-eng/trc20-ops-toolkit/issues/new?template=commercial_service_request.yml) or `24vivo@proton.me` before custom production starts.
- After checkout completes, email your ATLOS Order/Tx reference to **`24vivo@proton.me`** (`Subject: A-SKU-TRC20-29 Delivery`) for instant pack fulfillment.
