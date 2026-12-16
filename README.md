# solana-jito-core ⚡

[![Follow on GitHub](https://img.shields.io/github/followers/devsoniclk?label=Follow%20%40devsoniclk&style=social)](https://github.com/devsoniclk)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-green.svg)](https://python.org)

> **Lightweight Python SDK for building atomic transaction bundles and their JSON-RPC payloads for Jito Block Engine.**

---

### The Problem

Public Solana RPCs expose swap transactions directly to adversarial searchers who sandwich trades, drain slippage, and front-run Raydium/Pump.fun orderflow. 

**solana-jito-core** provides a lightweight, pure-Python abstraction to bundle signed transactions, pick a tip amount and tip account, and build the `sendBundle` request for Jito Block Engine, which keeps bundles out of the public mempool. Sending the request is up to you.

---

### Installation

```bash
pip install "git+https://github.com/devsoniclk/solana-jito-core.git"
```

---

### Quickstart

```python
from solana_jito_core import JitoBundle, TipOptimizer

# 1. Calculate optimal tip floor based on urgency
tip_info = TipOptimizer.calculate_tip("high")
print(f"Optimal Tip: {tip_info['tip_sol']}")

# 2. Build atomic bundle (base64 is what Jito recommends; base58 is deprecated)
bundle = JitoBundle(encoding="base64")
bundle.set_tip(tip_info["tip_lamports"])
# Jito only considers bundles that pay a tip. set_tip() records the amount and
# account; one of your signed transactions must transfer bundle.tip_lamports
# to bundle.selected_tip_account.
bundle.add_transaction(signed_swap_tx_with_tip)

# 3. Export JSON-RPC payload for Jito Block Engine
payload = bundle.to_json_rpc()
```

---

### CLI Tools

```bash
# Show the tip amount for a tier (fixed amounts, not live data)
jito-core tip --tier turbo

# Simulate bundle serialization
jito-core simulate --txs 2
```

---

### License
MIT License. Maintained by [Lakshitha Dananjaya](https://github.com/devsoniclk).
