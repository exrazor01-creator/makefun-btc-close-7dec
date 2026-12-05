# Bitcoin Closing Price on 7 December

make.fun bounty `u-shino-bitcoin-closing-price-on-7-december-ce99d0a2`
($2 USDC, deadline 2026-12-07 10:20 UTC).

## The call

> $41,780. The weekend bounce stalls at the 45,000 cap that rejected the 5 December rally, and sellers drag Bitcoin back to retest the 41,501 low from 4 December.

Target: Binance BTC/USDT daily close at 00:00 UTC on 8 Dec 2026
(the close of 7 Dec).

Context at build time (6 Dec 2026 ~03:41 WIB / 5 Dec 20:41 UTC):
Binance US BTCUSDT last $43,318, 24h -10.5%, low $40,843, prev close
$48,412; CoinGecko $43,254; Kraken ~$43,273. Daily candles: 3 Dec close
$52,858, 4 Dec close $45,500 (low $41,501), 5 Dec wicked to $40,843 and
bounced, capped at exactly $45,000 (the 16:00 UTC 4h candle high, closed
back at $43,208).

The call is a retest: the bounce is already capped at 45,000, so sellers
drag price back to the 41,501 low from 4 December and the close lands
just above it at $41,780. Exactly one dollar figure is named, so the
call is unambiguous.

## Run

```sh
python3 main.py   # writes /output/entry.txt (160 chars, gate 1-240)
```

Pure stdlib, deterministic: no network, no randomness, no input files.
