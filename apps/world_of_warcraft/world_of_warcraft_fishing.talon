app: world_of_warcraft
mode: user.fishing
-
settings():
    # Lower end-of-speech wait than the 0.3 default, so "fish" lands faster.
    # If this has no effect in this context, set speech.timeout globally.
    speech.timeout = 0.1

# Forever Fishing's Fishing Key (default space): casts, then reels in at the
# splash. Only bound while the addon's fishing bar is open. Kept as a bare
# key() on purpose: no Python on the latency-critical path.
fish: key(space)

# Same as the command-mode `bags open`.
bags open: user.wow_press("bags")

^command mode$: user.wow_fishing_mode_off()
