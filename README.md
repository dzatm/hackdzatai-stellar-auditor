# HackDzatai — Stellar Receipt Auditor

Batch-audit Stellar testnet transactions against expectations via Horizon and
export a hashed audit report. Built during Stellar Hacks: Full Orbit
(Dec 2026) by HackDzatai — angga Ramadan with AI agents. **AI disclosure:**
AI-assisted code/docs, team-reviewed; testnet only.

## Live proof
Audits our two testnet transactions (evidence anchor + payment) — see
`entries.json` and `audit_report.json`, both rows ok.

## How to run
```bash
python3 auditor.py entries.json
```
No keys needed; read-only Horizon calls. License: MIT.
Honest scope: memo/success checks only; no mainnet, no amount checks yet.
