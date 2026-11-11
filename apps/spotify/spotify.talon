app: spotify
-

# search
^please <user.text>$:
    user.spotify_mod("k")
    sleep(300ms)
    insert(user.text)
search open: user.spotify_mod("k")
go search: user.spotify_key("cmd-shift-l", "ctrl-l")

# help
help open: user.spotify_mod("/")

# playback
player (play | pause): key(space)
player shuffle: user.spotify_key("alt-s", "ctrl-s")
player repeat: user.spotify_key("alt-r", "ctrl-r")
player (mute | unmute): key(m)

# track
track next: key(down)
track (last | previous): key(up)
song (like | dislike): key(alt-shift-b)
library add: key(left)
queue add: key(right)

# pages
go library: key(alt-shift-0)
go playlists: key(alt-shift-1)
go podcasts: key(alt-shift-2)
go artists: key(alt-shift-3)
go albums: key(alt-shift-4)
go audiobooks: key(alt-shift-5)
go home: key(alt-shift-h)
go now playing: key(alt-shift-j)
go liked songs: key(alt-shift-s)
go made for you: key(alt-shift-m)
go new releases: key(alt-shift-n)
go charts: key(alt-shift-c)
go queue: key(alt-shift-q)
preferences open: user.spotify_mod(",")

# view
list filter: user.spotify_mod("f")
list select: user.spotify_mod("a")
menu open: key(alt-j)
playing switch: key(alt-shift-r)
bar switch: key(alt-shift-l)
