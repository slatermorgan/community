from talon import Context, Module, actions, cron, scope, settings

mod = Module()
ctx = Context()

mod.setting(
    "hold_dictation_release_delay",
    type=float,
    default=1.2,
    desc="Extra seconds to stay in the hold state after releasing the key, on top of speech.timeout, so the last phrase is processed first",
)
mod.setting(
    "hold_dictation_engine",
    type=str,
    default="Song (2026-09-20)",
    desc="Speech engine to use while the key is held. Empty string leaves the engine unchanged",
)

mod.setting(
    "hold_dictation_restore_engine",
    type=str,
    default="Conformer D (2025-01-06)",
    desc="Exact engine label to restore on release. speech.engine only reports the family (wav2letter), which would pick Talon's default Conformer instead of your model",
)

_MODES = ("sleep", "command", "dictation", "user.fishing")
_held = False
_saved_modes: set[str] | None = None  # None: modes were left unchanged
_saved_engine: str | None = None  # None: engine was left unchanged
_restore_job = None


def _cancel_restore() -> None:
    global _restore_job
    if _restore_job is not None:
        cron.cancel(_restore_job)
        _restore_job = None


def _restore() -> None:
    global _held, _saved_modes, _saved_engine, _restore_job
    _restore_job = None
    if not _held:
        return
    if _saved_modes is not None:
        actions.mode.disable("dictation")
        for m in _saved_modes:
            actions.mode.enable(m)
    if _saved_engine is not None:
        ctx.settings["speech.engine"] = (
            settings.get("user.hold_dictation_restore_engine") or _saved_engine
        )
    _held = False
    _saved_modes = None
    _saved_engine = None


@mod.action_class
class Actions:
    def hold_dictation_start():
        """Switch to dictation mode and the hold engine. Previous mode and engine are restored on release."""
        global _held, _saved_modes, _saved_engine
        _cancel_restore()  # pressed again before the delayed restore fired
        if _held:
            return  # key auto-repeat, or re-press during the release delay
        _held = True

        engine = settings.get("user.hold_dictation_engine")
        if engine:
            current = settings.get("speech.engine")
            if current != engine:
                _saved_engine = current
                ctx.settings["speech.engine"] = engine

        active = scope.get("mode")
        saved = {m for m in _MODES if m in active}
        if saved != {"dictation"}:
            _saved_modes = saved
            for m in _MODES:
                actions.mode.disable(m)
            actions.mode.enable("dictation")

    def hold_dictation_stop():
        """After a short delay, restore the previous mode and engine"""
        global _restore_job
        if not _held:
            return
        _cancel_restore()
        delay = settings.get("speech.timeout") + settings.get(
            "user.hold_dictation_release_delay"
        )
        _restore_job = cron.after(f"{int(delay * 1000)}ms", _restore)
