<p align="center"><img src="assets/logo.svg" alt="token-radar-01 logo" width="96"></p>

# token-radar-01

Token launch radar entry for make.fun: a dashboard that watches newly launched tokens.

![License MIT](https://img.shields.io/badge/license-MIT-green) ![TypeScript](https://img.shields.io/badge/typescript-blue)

## Features

- `main.ts` and `lib/`: the token watcher
- `dashboard/`: the radar dashboard UI
- `screenshots/`: captured dashboard views

## Usage

This repository is a make.fun token-radar entry; run it in the make.fun environment it was built for. See `main.ts` for the entry point.

## How it works

The watcher polls for new token launches and surfaces them on the dashboard so launches can be spotted early.

## Limitations

A radar, not a trading tool. It does not sign transactions and gives no financial advice; always verify a token yourself before acting.

## License

MIT. See [LICENSE](LICENSE).

## Freshness file check

Validate `.makefun/freshness.json` before publishing so a truncated signature or a round pasted as text cannot ship unnoticed:

```bash
python3 tools/cek_freshness.py
cd tools && python3 -m unittest -v
```

It checks the scheme, chain hash, round, signature, and wallet shapes without printing the signature or wallet values, exiting non-zero on any problem.
