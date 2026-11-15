from solana_jito_core.bundler import JitoBundle, TipOptimizer
import pytest

def test_bundle_creation():
    bundle = JitoBundle()
    bundle.add_transaction("tx1")
    bundle.add_transaction("tx2")
    assert len(bundle.transactions) == 2
    
    # Payload
    payload = bundle.to_json_rpc()
    assert payload["method"] == "sendBundle"
    assert payload["params"][0] == ["tx1", "tx2"]

def test_bundle_max_limit():
    bundle = JitoBundle()
    for i in range(5):
        bundle.add_transaction(f"tx{i}")
    with pytest.raises(ValueError):
        bundle.add_transaction("tx6")

def test_tip_optimizer():
    tip = TipOptimizer.calculate_tip("high")
    assert tip["tip_lamports"] == 250_000
