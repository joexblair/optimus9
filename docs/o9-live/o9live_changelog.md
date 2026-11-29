# o9-live tweak history

Timestamped log of tweaks **applied** to o9-live and ones **left in the dust** (with the reason). Big tweaks reference
their spec/memory rather than restate it (SRP). Newest first.

| date | tweak | status | reason | ref |
|---|---|---|---|---|
| 2026-11-27 | **disabled-until-built** — o9-live refuses to start (`macro_gate.require_macro_read` in `ops/run_o9live.py` and `RealtimeDriver.run`) | **APPLIED** | Joe 1127: *"ensure that o9-live can't start until we have a reliable read of any macro impacts"*, after the 2026-09-13 22:00 UTC selloff at the CME weekly reopen | `o9live_macro_impacts_spec.md` |
| 2026-07-09 | **o9_trade_archive** — durable closed-trade store, `mmdd_NN` labels (e.g. 0709_01), reset-immune | **APPLIED** | The ledger wipes on reset; the stop-tool needs a persistent trade history + stable pine labels | ledger `_archive`, `stop_emit.py` |
| 2026-07-09 | Exit **curl-cascade** — gate s7r breach-then-OOB-coarse-curl@105s + unlatch s5r coarse-curl@40s | **APPLIED** (folded to `lr_exit_v2`, DB `lp_config`) | +1.2% v2_walk (6wk); signal-timing, robust under cost; captures more MFE on a confirmed reversal | [[project_exit_curl]], `docs/exit_brd.md`, `exit_curl_ab.py` |
| 2026-07-09 | Fixed **take-profit** overlay | **DROPPED** | Catastrophic (−23%→−100%): caps fat-tail winners; give-back savings dwarfed. win% climbs while PnL→0 | [[project_exit_curl]] |
| 2026-07-09 | **Trailing-stop** overlay (naive + armed) | **DROPPED** | Catastrophic (best −49%): crypto intra-move whip chops any price-based exit. **Rule: exits must be signal-based** | [[project_exit_curl]] |
| 2026-07-09 | **Time-out** / max-hold exit | **DROPPED** (untested) | Superseded by the future **consolidation-detector** (forced clean optimal exit), parked post-SG | — |
| 2026-07-08 | **Hedge mode** — fx_position positionIdx legs (exchange) + per-side strategy legs (client) | **SHIPPED** (cutover 2026-07-09) | Realizes overlapping opposite legs (recovers 515/1953 dropped entries = the ~18% premium); backtest-match | [[project_hedge_dynamic_risk]], `docs/hedge_mode_spec.md` |
| 2026-07-08 | **RiskGovernor** + `risk_config` (dynamic leverage / pyramid gate / exposure cap) | BUILT (not wired) | v2_walk-grounded: cap 16× (stack p99), dd steps 2%/3.5% (drawdown p90/p95) | [[project_hedge_dynamic_risk]], `docs/dynamic_risk_spec.md` |
| 2026-07-08 | **filler_invisible** default ON | CONFIRMED (already on since 0705) | Re-validated: quality-neutral vs OFF; TV-parity; the 24% live-churn was a warmup-edge artifact | [[project_filler_invisible]] |
| 2026-07-08 | Seam grace **301→2000ms** | INTERIM | Late ticks mutate the std-sensitive BB → live↔backtest desync; 2000ms cuts it to ~6%. Proper fix = finalized-bar read | [[project_o9live_desync_fix]] |
| 2026-07-08 | **arm_delay** producer | **VOIDED** | Confirmed look-ahead (forward scan can't be clamped causal); the look-ahead-era PnL is void | [[project_tide_exit]] |
| 2026-10-23 | **walked slippage on the trade history** | LANDED | `OrderBookWalker` already computed it and `FxStore` already stored it; nothing printed it. Three columns: `Slip in`, `Slip out`, `Slip $`. Measured 4.72 bps round-trip mean against the 8.75 assumed | `o9live_spec.md` |
| 2026-10-23 | `ui_server._db` reads **`PK_DB_NAME`** | LANDED | It was a hard-coded `name="o9_live"` default while the rest of the stack read the env — a second instance's UI would have served the first's trades | `o9live_spec.md` |
| 2026-10-23 | **two instances, one shared infra** | DECIDED | Joe: per-instance trading db, shared klines/config. `fx_*` cannot be shared — `open_leg` returns any open row, so instance B would pyramid onto A | `o9live_spec.md` |
| 2026-10-23 | `/v5/execution/list` left alone | DECIDED-AGAINST | Real Bybit returns no slippage field; adding one drifts the contract `BybitClient` is a drop-in for. The UI reads `fx_fill` directly | `o9live_spec.md` |

## How to use
Add a row when a tweak lands in o9-live or is decided-against. Keep the `reason` to the one-line "why"; link the spec for
detail. This is the o9-live-specific decision trail (distinct from the backtest sweep logs like `exit_curl_ab.py`).
