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
