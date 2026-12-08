"""walkdb.py: the voting-sheet walk tables in pk_optimizer. HIS 1205 *"there's a new 'profit able' column D.  it will carry a
'x' if the ts is profitable.  you might want to store them in a db so that you can quickly recreate colD after each walk"*.
fdm3_walk_profitable: his marks, one row per (row time, trade dir) - what column D is refilled from after every walk.
fdm3_walk_row: every walk's kept rows, voters and all (rich data in DB tables, his 0802), keyed by the walk's name + knob hash."""
import sys, logging, json, hashlib
logging.disable(logging.INFO)
sys.path.insert(0, '/home/joe/thecodes'); sys.path.insert(0, '/home/joe/thecodes/docs/fdm3')
from optimus9 import DatabaseManager
from optimus9.config import get_db_config
T_MARK, T_ROW = 'fdm3_walk_profitable', 'fdm3_walk_row'
DDL = ["""CREATE TABLE IF NOT EXISTS %s (
  row_ts DATETIME NOT NULL COMMENT 'the sheet row time, UTC - the ltf row''s open',
  trade_dir VARCHAR(5) NOT NULL COMMENT 'long / short, as column C prints it',
  mark VARCHAR(8) NOT NULL COMMENT 'his column D text, x = profitable',
  first_seen_row INT NULL COMMENT 'the sheet row he marked it on, when first read',
  read_from VARCHAR(160) NULL COMMENT 'the xlsx it was read from',
  recorded_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (row_ts, trade_dir)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci""" % T_MARK,
"""CREATE TABLE IF NOT EXISTS %s (
  walk VARCHAR(64) NOT NULL COMMENT 'the walk: window + rule, e.g. 0829-0831 cp892 lb90 fw90',
  knob_hash CHAR(12) NOT NULL COMMENT 'sha256[:12] over every ruled fdm3 knob',
  checkpoint_ts DATETIME NOT NULL, trade_dir VARCHAR(5) NOT NULL,
  row_ts DATETIME NOT NULL COMMENT 'the sheet row time', offset_s INT NOT NULL COMMENT 'where the highest summed vote was, s from the checkpoint',
  summed_vote DECIMAL(8,2) NOT NULL COMMENT 'the summed vote the sheet row prints',
  sums_json VARCHAR(255) NOT NULL COMMENT 'summed vote per tested offset, s -> vote',
  voters_json VARCHAR(512) NOT NULL COMMENT 'the sheet row''s voter values, by his column headers',
  cp_3d TINYINT NOT NULL, cp_892_count INT NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (walk, knob_hash, checkpoint_ts, trade_dir)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci""" % T_ROW]
def db():
    d = DatabaseManager(**get_db_config()); d.connect(); return d
def knob_hash(weights=None):
    """1207: the page knobs, AND (since 'mixed-geq30 + hband-r-rev') the walk knobs and the voter weights - every knob that
    changes a walk row is in the key. Walks stored before 1207 20:xx carry the page-knob-only hash."""
    import fdm3_knobs as K
    items = sorted((n, str(getattr(K, n, None))) for n in K.RULED)
    if weights is not None:
        import fdm3_walk_knobs as WK
        items += sorted(('walk ' + n, str(getattr(WK, n, None))) for n in WK.RULED) + sorted(('weight ' + k, str(v)) for k, v in weights.items())
    return hashlib.sha256('|'.join('%s=%s' % kv for kv in items).encode()).hexdigest()[:12]
