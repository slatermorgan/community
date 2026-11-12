# Creating voice commands

Spoken commands in this repo are **noun, then verb**, then any qualifier:

```talon
<noun> <verb> [<qualifier>]
```

Say the thing first, then what to do with it. Related commands then sort together in `help search`, and names do not collide as easily. This is P01 in `CONTRIBUTING.md`.

```talon
tab close:
window next:
file save:
file copy path:
bookmark show:
downloads show:
folder new [<user.text>]:
panel terminal:
bar explore:
```

`file copy path` is noun `file`, verb `copy`, qualifier `path`. A new family should reuse one noun for every command in that family (`ticket copy id`, `ticket copy url`, `ticket copy title`).

## Spoken-form grammar

| Form | Meaning | Example |
| --- | --- | --- |
| `(a \| b)` | one of these is required | `tab (open \| new)` |
| `[word]` | optional word | `folder new [<user.text>]` |
| `<capture>` | an argument | `go tab <number>` |
| `{list}` | a value from a list | `snap <user.window_snap_position>` |
| `^` / `$` | the phrase is the whole utterance | `tab search <user.text>$:` |

Put the preferred word first inside `(a | b)`. `next` pairs with `last`; accept `previous` as an alias rather than as the main word: `tab (last | previous)`.

Optional words are for words people may omit, not for extra synonyms. A hard-to-recognize word can have one alias (`pace | paste`). Do not pile on aliases.

Group commands in the file under a comment, one noun per group.

## Families that are not noun-verb

Extend these in the shape they already have.

- **`go <place>`** for navigation: `go back`, `go tab <number>`, `go line end`, `go home`.
- **`<verb> that`** or **`<verb> it`** when the target is the current selection or page: `copy that`, `undo that`, `reload it`, `hunt this`.
- **`<action> <modifier>`** from `core/edit/edit.talon`: `select line`, `clear all`. New edit actions belong in that compound, not as a one-off phrase.
- **`help <topic>`**: `help search <user.text>$`.

Verb-then-noun phrases are legacy. `tags/browser/browser.talon` keeps `show downloads` only as an alias of `downloads show`, and `apps/slack/slack.talon` tells the user to say `section next` instead of `next section`. New commands use the noun-verb form. Do not add a verb-noun alias.

## Where the command goes

| Scope | Location | Header |
| --- | --- | --- |
| Everywhere | `core/` | none, or a mode/tag matcher |
| Shared by every app with a tag | `tags/<tag>/` | `tag: user.tabs` |
| One desktop app | `apps/<app>/` | `app: chrome` |
| One website | `apps/<app>/` | `tag: browser` and `browser.host: github.com` |
| One language | `lang/<language>/` | `code.language: python` |

A tag file declares `tag: user.tabs` in the header. An app turns that behavior on inside the command block with `tag(): user.tabs`.

Match websites with an exact host, as `apps/github/github_web.talon` does. Anchor a regex when subdomains are required: `browser.host: /^(.+\.)?example\.com$/`.

Define a desktop app in Python, then use the short name in `.talon`:

- macOS: `app.bundle: com.google.Chrome`
- Windows: both `app.name` and `app.exe`, each in its own matcher
- The `.talon` file then says `app: chrome`

See `apps/chrome/chrome.py`.

## What the command should call

Call an existing action when one exists.

```talon
tab close: user.tab_close_wrapper()
file save: edit.save()
go back: user.go_back()
```

Use `key()` for a shortcut that has no action. Quote chords that contain punctuation: `key("cmd-shift-.")`. Indent a multi-statement body by four spaces. `sleep` between opening a palette and typing into it.

User-editable choices go in a `.talon-list` file (`list: user.git_command`), not a Python list, unless Python has to build the list.

## Before adding a phrase

Search `.talon` files for the words. A command in a more specific context overrides the same phrase from a general one, so `copy url` inside `browser.host: linear.app` replaces the browser command `copy url` on that site. Pick a noun that does not steal a global phrase (`ticket copy url`).

`help search <phrase>` is the same check from inside Talon.
