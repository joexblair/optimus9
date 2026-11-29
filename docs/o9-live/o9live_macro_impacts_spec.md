# o9-live macro impacts — spec

**STATUS: o9-live is `disabled-until-built`.** It refuses to start until there is a reliable read of macro impacts
(`optimus9/live/macro_gate.py`, since 2026-11-27).

HIS WORDS, 2026-11-27: *"add a disabled-until-built tag on o9-live.  we'll need to find a way to handle these events, even
if it's just simply closing all trades and standing down.  make your notes in a new o9-live macro impacts spec, and
ensure that o9-live can't start until we have a reliable read of any macro impacts"*.

The question before it, the same day: *"what macro event would create the selloff at 09-13 2200 UTC?  check all of the
relevant financial calendars - let's get an understanding"*.

**GOAL (his words):** handle these events, *"even if it's just simply closing all trades and standing down"*, and never
start o9-live without *"a reliable read of any macro impacts"*.

Nothing below section 1 is ruled. Sections 2-5 are my notes for him, and section 6 is his open questions.

---

## 1. What is built (2026-11-27)

| piece | where | what it does |
|---|---|---|
| the tag | `macro_gate.TAG = 'disabled-until-built'` | names o9-live's state; printed by every refusal |
| the start gate | `macro_gate.require_macro_read()`, called first in `ops/run_o9live.py` (the launcher the Docker image also runs) and at the top of `RealtimeDriver.run` (the realtime loop, whatever launched it) | raises SystemExit, exit code 1, with the message *"o9-live is disabled-until-built: no macro-impacts read is built. It cannot start until there is a reliable read of macro impacts - see docs/o9-live/o9live_macro_impacts_spec.md"* |
| the unlock | `macro_gate.macro_read_ready()` | returns not-ready: no read is built. When one is, this is the one place that asks it, at the standard he rules (section 6) |

- **No override.** There is no environment switch around the gate: his *"can't start"* (MINE, the reading).
- **Checked 2026-11-27 21:23 UTC:**
  - `ops/run_o9live.py` refuses with exit code 1 before the launcher opens its connections. It was pointed at a closed port, so nothing could trade had the gate failed.
  - `RealtimeDriver.run` refuses before its first bar, with exit code 1.
  - `tests/test_live_app_sizing.py` still passes, 4 of 4.
- **Not gated** (MINE, each is not o9-live's realtime loop):
  - fakeAPI;
  - the o9 diagnostic services (net probe, WAN reload, recon watcher, feed errors, UI server);
  - `ops/e2e_o9live.py`, a fill-plumbing test on fixed past timestamps.
- **Where it applies:** this working tree, on branch `causal/lookahead`. The `live` branch, which the 2026-07 forward-test host `sg-app-01` ran, does not carry it.
- **o9-live's last local run:** the octo producer's log, `o9live_octo.log`, ends 2026-10-16 10:29:21. On 2026-11-27 no o9-live process was running.

## 2. The case that raised it: 2026-09-13 22:00 UTC

The book's symbol is FARTCOINUSDT. This is the selloff on the tape, with the change measured from the Friday US stock close:

| time (UTC) | price | change from 2026-09-11 20:00 |
|---|---|---|
| 2026-09-11 20:00 | 0.14396 | 0.00% |
| 2026-09-12 18:00 | 0.14511 | +0.80% |
| 2026-09-13 12:00 | 0.14068 | −2.28% |
| 2026-09-13 21:55 | 0.14176 | −1.53% |
| 2026-09-13 22:28 (the low, 0.13633) | 0.13754 | −4.46% |
| 2026-09-14 02:15 | 0.14193 | −1.41% |

- **Size and timing:** from the 22:00 open of 0.14189 to the 0.13633 low at 22:28 is −3.92%. The price was back to the 22:00 level by 02:15.
- **Volume:** the 22:00 minute traded 610,608, against 5,747 to 32,654 in each of the 5 minutes before. The biggest minutes were 22:02 (2,055,776) and 22:28 (2,220,559).
- **What the minute is:** 22:00 UTC on a Sunday is the CME Globex weekly reopen, 17:00 Chicago time, under US summer time. CNBC's Sunday live blog, entries timed 18:08-18:10 New York time, reported:

| market | move just after the reopen |
|---|---|
| Nasdaq 100 futures | −1.2% |
| S&P 500 futures | −0.5% |
| Dow futures | −0.3% |
| WTI / Brent | +2.3% ($102.38 / $107.02) |

- **The weekend news that open priced:**
  - Sat 2026-09-12: Anthropic's CEO published "We Must Pace the Frontier", asking AI companies to slow their most powerful models, and other AI leaders backed it. Chip stocks fell 5-6% on Monday.
  - Thu 2026-09-10 to Fri 2026-09-11: Saudi Arabia shut the East-West pipeline after drone strikes.
  - The backdrop: the Fed decision on Wed 2026-09-16, with about 88-92% odds of a hike priced after August CPI of 3.4% (Fri 2026-09-11). The US 10-year yield was near 5%.
- **No scheduled release** was found at 22:00 UTC that Sunday, on the US, NZ, Japan or China calendars.
- **The link is timing only:** FARTCOIN fell on the same minute the futures reopened. No other link is measured.
- **Sources:** [research_20260913_2200_sources.md](../fdm3/research_20260913_2200_sources.md).

## 3. What a macro impact can be (MY notes, for his ruling)

| kind | example | known ahead? | where a read could come from |
|---|---|---|---|
| a scheduled release | the Fed decision 2026-09-16; US CPI 2026-09-11 | date and time, yes | an economic calendar |
| a market reopen or open | CME Globex weekly reopen: Sunday 22:00 UTC under US summer time, 23:00 UTC under US winter time (from 2026-11-01); the US stock open, 13:30 / 14:30 UTC | yes, a fixed clock | the clock, no feed |
| weekend or overnight news priced at a reopen | 2026-09-12's AI essay and 2026-09-10/11's pipeline, priced at 2026-09-13 22:00 | the reopen yes, the news no | a news read plus the clock |
| unscheduled news while markets trade | wars, policy statements | no | a news feed, or the tape's own price and volume |
| crypto-only | exchange outages, delistings, ETF flows, US crypto votes (the Clarity Act, week of 2026-09-14) | partly | crypto calendars, exchange status pages |

## 4. Responses

- **His floor:** *"simply closing all trades and standing down"*.
- **Already built in o9-live** (security spec section 7):
  - operator halt, `o9_control.halted`, which stops new trades while closes still run;
  - operator flatten, `o9_control.flatten_req`, which closes both legs on the next bar.
- **MINE:** a macro stand-down could set these two the way the UI does, so no new close path is needed.
- **Not ruled:** when to stand down, for how long, when to resume, and halt only or flatten and halt (section 6).

## 5. "A reliable read" (MY notes, for his ruling)

- **What the gate needs to ask:** whether a read exists and is fresh, and what it says now and for the next window.
- **Reliable could mean:**
  - more than one source;
  - a freshness limit;
  - no read means stand down (fail-closed).
  These are his values to set.
- **A measurement the tape can give before any build:** FARTCOIN's move after each scheduled US release and each Sunday reopen on the 94-day tape, beside its move in an ordinary window. That shows which kinds of event move this book. Not run.

## 6. Open questions (his)

1. Which kinds in section 3 count?
2. The action: flatten and halt, or halt new trades only?
3. The stand-down window for a known event: how long before, how long after (minutes, his knobs)?
4. The resume rule: the clock, or a read of the tape?
5. Unscheduled news: in the first build, or scheduled events and reopens first?
6. The sources, and what makes the read reliable (section 5)?
7. A read that fails while o9-live runs: stand down?
8. The unlock: the gate opens when he rules the read reliable, and that ruling moves `TAG` and `macro_read_ready` in the same change.

## Change log

| date | change |
|---|---|
| 2026-11-27 | written (his 1127). `macro_gate.py` built; `ops/run_o9live.py` and `RealtimeDriver.run` refuse to start; tag `disabled-until-built` |
