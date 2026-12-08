#!/usr/bin/env python3
"""One bold line: crypto and AI in 2027 — round 3 (the final).

The call is a mechanism, not a price target. Rounds 1 and 2 both bet on
price levels and both finished near the bottom, so round 3 bets on the
structure instead: by mid-2027 thousands of AI agents trade the same
markets off the same few price feeds. One poisoned feed, one second,
every agent sells at once. That is the first flash crash caused entirely
by machines, and its size is the agent share of the leveraged book.

Market snapshot, researched 8 December 2026 (all public sources):
  - BTC about $47,544 at 18:37 UTC, inside the day's $46,191-$48,168 range
  - 5 December low $40,833 after the NSA quantum warning; +17% bounce off it
  - BTC futures open interest 803,000 BTC, a one-year high, +13% in four days
  - Fed decision 9 December: a 25 bp hike is ~97% priced in, to 4.00-4.25%
  - Agent wallets have been live since February 2026; agents already pay
    each other through x402 machine payments

The model: open-interest notional times the agent-run share of futures
flow, dumped in a single second when the shared feed lies.
"""

import os
import re
import sys

# --- researched inputs: 8 December 2026 -------------------------------------
# Sources (public, checked 8 Dec 2026 ~18:37 UTC): BTC $47,544 and the
# $46,191-$48,168 day range from the Binance BTC/USDT snapshot; the $40,833
# 5 Dec low and the 803,000 BTC futures open interest from the 8 Dec market
# coverage; the ~97% priced-in 25 bp Fed hike for 9 Dec from Polymarket via
# crypto.news; agent wallets live since Coinbase's February 2026 launch,
# with x402 machine payments. June 2027 is the model's timing assumption:
# six months for agent-run flow to reach a quarter of the leveraged book.
BTC_USD = 47_544            # BTC price, 8 Dec 2026 ~18:37 UTC
BTC_DAY_LOW = 46_191        # low of the 8 Dec range
BTC_DAY_HIGH = 48_168       # high of the 8 Dec range
BTC_DEC5_LOW = 40_833       # 5 Dec flush low, after the NSA quantum warning
FUTURES_OI_BTC = 803_000    # BTC futures open interest, a one-year high
FED_HIKE_BP = 25            # basis points, priced ~97% for 9 Dec 2026
FED_TARGET_TOP = 4.25       # percent, top of the new funds range

# --- model assumptions for June 2027 (labelled, not observed) ---------------
AGENT_SHARE = 0.24          # share of futures flow run by AI agents
AGENT_COUNT = 12_000        # funded agent traders sharing the same feeds
DUMP_SECONDS = 1            # the whole cascade lands in one second
CALL_MONTH = "June 2027"


def open_interest_notional():
    """Dollar size of the leveraged book: OI in BTC times the BTC price."""
    return FUTURES_OI_BTC * BTC_USD


def agent_cascade_usd():
    """Dollars the agents dump together: notional times the agent share."""
    return open_interest_notional() * AGENT_SHARE


def wipe_billions():
    """Cascade size rounded to whole billions, the number in the line."""
    return round(agent_cascade_usd() / 1_000_000_000)


def build_line():
    """Assemble the single bold line from the computed numbers."""
    billions = wipe_billions()
    agents = f"{AGENT_COUNT:,}"
    return (
        f"In {CALL_MONTH}, one poisoned price feed makes {agents} AI agents "
        f"dump the same token in one second, erasing ${billions} billion "
        f"before any human can hit pause."
    )


def own_stats(path):
    """Count this file's lines, comments, TODO markers and functions."""
    text = open(path, encoding="utf-8").read()
    lines = text.splitlines()
    comments = sum(1 for ln in lines if ln.strip().startswith("#"))
    # Markers count only in comment lines: the counting code itself names
    # the marker, and counting its own lines would be a false positive.
    todos = sum(1 for ln in lines if ln.strip().startswith("#") and "TODO" in ln)
    funcs = len(re.findall(r"^def ", text, flags=re.M))
    return len(lines), comments, todos, funcs


def write_entry(line):
    """Write the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(entry_path, 0o644)
    return entry_path


def main():
    # Sanity checks on the researched inputs before any arithmetic.
    assert BTC_DAY_LOW <= BTC_USD <= BTC_DAY_HIGH, "price outside 8 Dec range"
    assert BTC_DEC5_LOW < BTC_USD, "bounce must sit above the 5 Dec low"
    assert FUTURES_OI_BTC > 0 and AGENT_SHARE > 0, "book and share positive"
    assert 0 < AGENT_SHARE < 1, "agent share is a fraction"
    assert FED_HIKE_BP == 25, "the priced-in hike is 25 bp"

    notional = open_interest_notional()
    cascade = agent_cascade_usd()
    billions = wipe_billions()

    # The call only stands if the arithmetic lands on a round, bold number.
    assert billions == 9, f"expected a $9B cascade, got ${billions}B"
    assert cascade > 9_000_000_000, "cascade must clear $9B before rounding"
    assert notional > 38_000_000_000, "OI notional must exceed $38B"

    line = build_line()
    assert line.count(".") == 1, "the entry is a single sentence"
    assert "$9 billion" in line and "12,000" in line, "numbers in the line"
    assert len(line) <= 200, "entry title limit is 200 characters"

    path = write_entry(line)
    print(line)
    lines, comments, todos, funcs = own_stats(__file__)
    print(
        f"[stats] notional=${notional:,} cascade=${cascade:,.0f} "
        f"({billions}B) lines={lines} comments={comments} "
        f"todos={todos} functions={funcs} entry={path}",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
