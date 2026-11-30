# Hold F5 to dictate; release to restore the previous modes.
# Needs "Use F1, F2, etc. keys as standard function keys" in macOS settings.
key(f5:down): user.hold_dictation_start()
key(f5:up): user.hold_dictation_stop()
