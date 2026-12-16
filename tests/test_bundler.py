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


def test_base64_bundle_declares_its_encoding():
    bundle = JitoBundle(encoding="base64")
    bundle.add_transaction("AQID")
    assert bundle.to_json_rpc()["params"] == [["AQID"], {"encoding": "base64"}]


def test_default_payload_is_unchanged():
    bundle = JitoBundle()
    bundle.add_transaction("tx1")
    assert bundle.to_json_rpc()["params"] == [["tx1"]]


def test_unknown_encoding_is_rejected():
    with pytest.raises(ValueError):
        JitoBundle(encoding="hex")


def test_cli_rejects_too_many_transactions(monkeypatch, capsys):
    from solana_jito_core.cli import main

    monkeypatch.setattr("sys.argv", ["jito-core", "simulate", "--txs", "6"])
    with pytest.raises(SystemExit) as exc:
        main()
    assert exc.value.code == 2
    assert "--txs must be between 1 and 5" in capsys.readouterr().err
