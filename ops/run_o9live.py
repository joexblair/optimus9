"""Run o9-live REALTIME (processes-first, before containers): RealtimeDriver → O9LiveApp → BybitAdapter
→ fakeAPI (live book). Strategy reads the live tape; o9 records in o9_live; fills over HTTP to fakeAPI.
Needs a fakeAPI running (uvicorn services.fakeapi.app:app, O9_LIVE_BOOK=<symbol>, PK_DB_NAME=o9_live)."""
import os
os.environ.update({k: "1" for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")})
import sys
sys.path.insert(0, "/home/joe/thecodes")
# HIS 1127: o9-live is DISABLED-UNTIL-BUILT - *"ensure that o9-live can't start until we have a reliable read of any macro
# impacts"*. First, before the launcher opens its own connections or builds anything. docs/o9-live/o9live_macro_impacts_spec.md
from optimus9.live.macro_gate import require_macro_read
require_macro_read()
from optimus9.config import get_db_config
from optimus9 import DatabaseManager
import bias_machine as bm
from optimus9.analysis.lr import lr_config
from sweep_eval import BASE_BIAS
from optimus9.live.exchange import HmacSigner, BybitV5Client, BybitAdapter
from optimus9.live.sizing import PositionSizer
from optimus9.live.strategy import StrategyLoop
from optimus9.analysis.lr_v2 import v2_walk_ad, v2_walk_arm, v2_walk_diag
from optimus9.analysis.greenfield_producer import greenfield_cascade   # 0708: greenfield CAUSAL arm -> o9's s3s4 gate + o9's finisher
from optimus9.live.ledger import O9Ledger
from optimus9.live.app import O9LiveApp
from optimus9.live.control import O9Control
from optimus9.live.health import HealthStore
from optimus9.live.state_log import StateLogger
from optimus9.live.driver import RealtimeDriver

FAKEAPI = os.environ.get("O9_FAKEAPI_URL", "http://127.0.0.1:8098")
SYM = os.environ.get("O9_SYMBOL", "FARTCOINUSDT")
MODE = os.environ.get("O9_SIZE_MODE", "dynamic5x")               # ramp to the 66k-coin cap via leverage
PRODUCER = os.environ.get("O9_PRODUCER", "ad")                   # 'ad'=v2_walk_ad (look-ahead arm-delay) · 'gf'=greenfield CAUSAL entry (0708) · 'diag'=free-fire #54 probe · 'arm'=arm-triggered only, no gate/finishers (0709 overnight arm recon) · 'octo'=octo-freedom (1002, its own decide layer - see below)
_PRODUCERS = {"ad": v2_walk_ad, "gf": greenfield_cascade, "diag": v2_walk_diag, "arm": v2_walk_arm}

dev = DatabaseManager(**get_db_config()); dev.connect()          # live tape (own o9_live collector = later)
o9cfg = get_db_config(); o9cfg["database"] = "o9_live"
o9 = DatabaseManager(**o9cfg); o9.connect()
tp = dev.execute("SELECT tp_pk FROM trading_pairs WHERE tp_symbol_bybit=%s", (SYM,), fetch=True)[0]["tp_pk"]

bcfg = bm.BiasConfig(**BASE_BIAS)
if PRODUCER == "octo":
    # octo-freedom (Joe 1001/1002): its own decide layer, NOT a StrategyLoop producer - StrategyLoop runs two
    # books with pyramids and v2's exits. 104 h window (24 h + 80 h, Joe "#3 window is approved"), NOT the
    # 8 h + 6 h below, which was sized for v2's lines. docs/octo-freedom/1002_live_producer.md
    from optimus9.live.octo_loop import OctoLoop
    strat = OctoLoop(dev, bcfg)
else:
    strat = StrategyLoop(dev, bcfg, lr_config(dev), SYM, buffer_hours=8, warmup_hours=6,   # sweep-measured floors lb=6h/wm=4h (+margin); reproduces 12/24 exactly. TODO DB-source
                         producer=_PRODUCERS[PRODUCER])
adapter = BybitAdapter(BybitV5Client(FAKEAPI, HmacSigner("o9-fake-key", "o9-fake-secret")), SYM)
ledger = O9Ledger(o9, SYM, start_equity=float(os.environ.get("O9_START_EQUITY", "888")))   # Joe 1005: "888" (was 500)
control = O9Control(o9)
health = HealthStore(o9)                                          # cascade phase + loop_ms heartbeat → UI
STATE_LOG = os.environ.get("O9_STATE_LOG", "/home/joe/thecodes/o9_state.log")
state_logger = StateLogger(o9, STATE_LOG)                         # edge-triggered cascade state-change log (DB + file)
# dynamic_leverage reads the stop the trade book places, so a stop ruling moves the leverage in the same
# change (Joe 1005). octo: wsf_trade_config mae_cap (0.70). Other producers have no single stop -> None,
# and the sizer refuses dynamic_leverage for them rather than guess.
STOP_PCT = strat.cfg.mae_cap if PRODUCER == "octo" else None
app = O9LiveApp(strat, PositionSizer(max_order=66000, stop_pct=STOP_PCT), adapter, ledger, control, SYM,
                health=health, state_logger=state_logger)

print("o9-live REALTIME · fakeAPI=%s · symbol=%s · mode=%s · producer=%s · equity=$%.0f" % (FAKEAPI, SYM, MODE, PRODUCER, ledger.equity()), flush=True)
DELAY_MS = int(os.environ.get("O9_DELAY_MS", "700"))            # seam grace: wait for LATE ticks of the closed kline before reading (was 301ms; too short — late ticks mutated the BB → live<->backtest desync, Joe 0708)
RealtimeDriver(app, dev, tp, delay_ms=DELAY_MS).run(max_bars=None)   # forever — trades when the strategy fires
