# solana-jito-core ⚡

[![Follow on GitHub](https://img.shields.io/github/followers/devsoniclk?label=Follow%20%40devsoniclk&style=social)](https://github.com/devsoniclk)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-green.svg)](https://python.org)

> **Lightweight Python SDK for constructing, simulating, and broadcasting sandwich-proof atomic transaction bundles to Jito Block Engine.**

---

### The Problem

Public Solana RPCs expose swap transactions directly to adversarial searchers who sandwich trades, drain slippage, and front-run Raydium/Pump.fun orderflow. 

**solana-jito-core** provides a lightweight, pure-Python abstraction to bundle transactions, attach dynamic validator tips, and route them directly to Jito Block Engine's private validator mempool with zero sandwich risk.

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

# 2. Build atomic bundle
bundle = JitoBundle()
bundle.add_transaction(signed_swap_tx)
bundle.set_tip(tip_info["tip_lamports"])

# 3. Export JSON-RPC payload for Jito Block Engine
payload = bundle.to_json_rpc()
```

---

### CLI Tools

```bash
# Calculate real-time tip requirements
jito-core tip --tier turbo

# Simulate bundle serialization
jito-core simulate --txs 2
```

---

### License
MIT License. Maintained by [Lakshitha Dananjaya](https://github.com/devsoniclk).
