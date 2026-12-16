import argparse
import json
from .bundler import JitoBundle, TipOptimizer

def main():
    parser = argparse.ArgumentParser(description="solana-jito-core: Private MEV Bundle Dispatcher")
    subparsers = parser.add_subparsers(dest="command")

    tip_parser = subparsers.add_parser("tip", help="Calculate recommended tip floor")
    tip_parser.add_argument("--tier", choices=["low", "medium", "high", "turbo"], default="medium")

    sim_parser = subparsers.add_parser("simulate", help="Simulate bundle packaging")
    sim_parser.add_argument("--txs", type=int, default=2, help="Number of test transactions")

    args = parser.parse_args()

    if args.command == "tip":
        res = TipOptimizer.calculate_tip(args.tier)
        print(json.dumps(res, indent=2))
    elif args.command == "simulate":
        if not 1 <= args.txs <= JitoBundle.MAX_BUNDLE_TXS:
            parser.error(f"--txs must be between 1 and {JitoBundle.MAX_BUNDLE_TXS}")
        bundle = JitoBundle()
        for i in range(args.txs):
            bundle.add_transaction(f"mock_tx_payload_signature_data_{i}")
        bundle.set_tip(100_000)
        print(f"✅ Bundle constructed with {len(bundle.transactions)} transactions.")
        print(f"📦 Jito RPC Payload:\n{json.dumps(bundle.to_json_rpc(), indent=2)}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
