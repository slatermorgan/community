from talon import Module, actions, app

mod = Module()

mod.apps.spotify = """
os: mac
and app.bundle: com.spotify.client
"""
mod.apps.spotify = r"""
os: windows
and app.name: Spotify
os: windows
and app.exe: /^spotify\.exe$/i
"""
mod.apps.spotify = """
os: linux
and app.name: Spotify
os: linux
and app.exe: spotify
"""


@mod.action_class
class Actions:
    def spotify_mod(key: str):
        """Press key with cmd on Mac and ctrl on Windows and Linux"""
        if app.platform == "mac":
            actions.key(f"cmd-{key}")
        else:
            actions.key(f"ctrl-{key}")

    def spotify_key(mac: str, other: str):
        """Press the Mac shortcut, or the Windows and Linux shortcut"""
        if app.platform == "mac":
            actions.key(mac)
        else:
            actions.key(other)
