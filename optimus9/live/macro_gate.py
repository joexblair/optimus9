"""o9-live's macro-impacts start gate - HIS 1127. o9-live is DISABLED-UNTIL-BUILT.

HIS WORDS 2026-11-27: *"add a disabled-until-built tag on o9-live.  we'll need to find a way to handle these events, even
if it's just simply closing all trades and standing down.  make your notes in a new o9-live macro impacts spec, and
ensure that o9-live can't start until we have a reliable read of any macro impacts"*.

THE SPEC: docs/o9-live/o9live_macro_impacts_spec.md - the case (the 2026-09-13 22:00 UTC selloff), what is built, and
his open questions.

THE GATE: require_macro_read() is the first thing o9-live's realtime start does (ops/run_o9live.py, and
RealtimeDriver.run). It raises SystemExit unless macro_read_ready() says a reliable read of macro impacts exists. No
read is built, so it always refuses. There is no override: his *"can't start"* (MINE, no environment switch).

WHEN A READ IS BUILT: macro_read_ready() is the one place that asks it - the read's own health check, at Joe's ruled
standard of "reliable" - and TAG moves only on his ruling.
"""
TAG = 'disabled-until-built'
SPEC = 'docs/o9-live/o9live_macro_impacts_spec.md'


def macro_read_ready():
    """Is there a reliable read of macro impacts. -> (ready, why). None is built, so never ready."""
    return False, 'no macro-impacts read is built'


def require_macro_read():
    """Refuse o9-live's start unless the macro-impacts read is ready. -> None, or raises SystemExit."""
    ok, why = macro_read_ready()
    if not ok:
        raise SystemExit('o9-live is %s: %s. It cannot start until there is a reliable read of macro impacts - see %s'
                         % (TAG, why, SPEC))
