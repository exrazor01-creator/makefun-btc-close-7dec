"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short forecast to /output/entry.txt (gate: 1-240 chars, UTF-8).
Pure stdlib, deterministic: no network, no randomness, no input files.

Call: BTC closes at $41,780 (Binance BTC/USDT daily close, 00:00 UTC
8 Dec 2026 - the close of 7 Dec 2026).
Context at build time (6 Dec 2026 ~03:41 WIB / 5 Dec 20:41 UTC):
  Binance US BTCUSDT last $43,318, 24h -10.5%, low $40,843, prev close
  $48,412; CoinGecko $43,254; Kraken ~$43,273.
  Daily candles: 3 Dec close $52,858, 4 Dec close $45,500 (low $41,501),
  5 Dec wicked to $40,843 and bounced, capped at exactly $45,000 (the
  16:00 UTC 4h candle high, closed back at $43,208).
Reasoning: the weekend bounce stalls at the 45,000 cap that rejected
the 5 December rally, and sellers drag price back to retest the 41,501
low from 4 December. The text names exactly ONE dollar figure
($41,780) so the call is unambiguous: the 45,000 cap and the 41,501
low are named as levels, not as competing prices.
"""

import os

FORECAST = (
    "$41,780. The weekend bounce stalls at the 45,000 cap that rejected "
    "the 5 December rally, and sellers drag Bitcoin back to retest the "
    "41,501 low from 4 December."
)


def verify() -> None:
    """Re-read the written file and confirm it passes the RULES.txt gate."""
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    assert text == FORECAST, "written file differs from FORECAST"
    assert "$41,780" in text, "entry must name the $41,780 call"
    assert text.count("$") == 1, "entry must name exactly one price"
    assert "45,000 cap" in text, "entry must name the 45,000 cap level"
    assert "41,501 low" in text, "entry must name the 41,501 low level"
    assert text.count(".") == 2, "entry must be price + one sentence"
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"
    print(f"Verified /output/entry.txt: {len(text)} chars, call $41,780 present")


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")
    print(text)
    verify()


if __name__ == "__main__":
    main()
