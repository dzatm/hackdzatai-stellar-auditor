#!/usr/bin/env python3
"""HackDzatai — Stellar Receipt Auditor.
Batch-audit Stellar testnet tx hashes against expectations (memo type/text,
success) via Horizon; export a hashed audit report."""
import argparse, hashlib, json, sys, urllib.request
HORIZON = "https://horizon-testnet.stellar.org"
def audit(entries):
    rows = []
    for e in entries:
        with urllib.request.urlopen(f"{HORIZON}/transactions/{e['tx_hash']}", timeout=20) as r:
            tx = json.load(r)
        ok = bool(tx.get("successful")) and all(
            str(tx.get(k)) == str(v) for k, v in e.get("expect", {}).items())
        rows.append({"tx_hash": e["tx_hash"], "ok": ok, "ledger": tx.get("ledger"),
                     "created_at": tx.get("created_at"), "memo_type": tx.get("memo_type")})
    report = {"network": "testnet", "rows": rows,
              "all_ok": all(r["ok"] for r in rows)}
    report["report_sha256"] = hashlib.sha256(
        json.dumps(report, sort_keys=True).encode()).hexdigest()
    return report
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("entries_json")
    report = audit(json.load(open(p.parse_args().entries_json)))
    print(json.dumps(report, indent=2)); sys.exit(0 if report["all_ok"] else 1)
