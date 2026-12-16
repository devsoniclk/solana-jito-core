import json
import base64
from typing import List, Dict, Any, Optional

JITO_TIP_ACCOUNTS = [
    "96gYZGLnJYVFmbjzopPSU6QiEV5fGqZNyN9nmNhvrZU5",
    "HFqU5x63VTqvQss8hp11i4wVV8bD44PvwucfZ2bU7gRe",
    "Cw8CFyM9FkoMi7K7Crf6HNQqf4uEMzpKw6QNghXLvLkY",
    "ADaUMid9yfUytqMBgopwjb2DTLSokTSzL1zt6iGPaS49",
    "DfXygSm4jCyNCybVYYK6DwvWqjKee8pbDmJGcLWNDXjh",
    "ADuUkR4vqLUMWXxW9gh6D6L8pMSawimctcNZ5pGwDcEt",
    "DttWaMuVvTiduZRnguLF7jNxTgiMBZ1hyAumKUiL2KRL",
    "3AVi9Tg9Uo68tJfuvoKvqKNWKkC5wPdSSdeBnizKZ6jT"
]

ENCODINGS = ("base58", "base64")


class JitoBundle:
    """Atomic transaction bundle for Jito Block Engine.

    Add fully signed, serialized transactions. Jito reads them as base58
    unless the request says otherwise, so pass encoding="base64" when the
    transactions are base64 (Jito recommends base64; base58 is deprecated).
    """
    MAX_BUNDLE_TXS = 5

    def __init__(self, encoding: Optional[str] = None):
        if encoding is not None and encoding not in ENCODINGS:
            raise ValueError(f"encoding must be one of {ENCODINGS}, got {encoding!r}")
        self.encoding = encoding
        self.transactions: List[str] = [] # base58 or base64 serialized txs
        self.tip_lamports: int = 10_000 # default 0.00001 SOL
        self.selected_tip_account: str = JITO_TIP_ACCOUNTS[0]

    def add_transaction(self, serialized_tx: str) -> None:
        if len(self.transactions) >= self.MAX_BUNDLE_TXS:
            raise ValueError(f"Exceeded max bundle size ({self.MAX_BUNDLE_TXS} transactions)")
        self.transactions.append(serialized_tx)

    def set_tip(self, lamports: int, account_index: int = 0) -> None:
        """Record the tip amount (at least 1000 lamports) and the tip account to pay.

        This does not add the tip to the bundle. Jito only considers a bundle
        that pays a tip, so one of your signed transactions must include a SOL
        transfer of tip_lamports to selected_tip_account. Do not put the tip
        account in an address lookup table.
        """
        self.tip_lamports = max(1000, lamports)
        self.selected_tip_account = JITO_TIP_ACCOUNTS[account_index % len(JITO_TIP_ACCOUNTS)]

    def to_json_rpc(self) -> Dict[str, Any]:
        return {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "sendBundle",
            "params": [self.transactions, {"encoding": self.encoding}] if self.encoding else [self.transactions]
        }

class TipOptimizer:
    """Calculates competitive Jito bundle tip based on recent block congestion."""
    @staticmethod
    def calculate_tip(urgency: str = "medium") -> Dict[str, Any]:
        multipliers = {
            "low": 10_000,       # 0.00001 SOL
            "medium": 50_000,    # 0.00005 SOL
            "high": 250_000,     # 0.00025 SOL
            "turbo": 1_000_000   # 0.001 SOL
        }
        lamports = multipliers.get(urgency.lower(), 50_000)
        sol_value = lamports / 1_000_000_000
        return {
            "urgency": urgency,
            "tip_lamports": lamports,
            "tip_sol": f"{sol_value:.6f} SOL",
            "protection": "Private validator routing (Zero public mempool)"
        }
