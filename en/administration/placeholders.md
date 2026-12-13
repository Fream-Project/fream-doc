# Placeholders

Placeholders are names in braces that the client replaces right before a step runs. If a placeholder remains afterwards, the step fails with an error. Typos therefore never lead to unexpected paths.

## Paths of the game

| Placeholder | Value | Available |
|---|---|---|
| `{GAME_DIR}` | Folder of the installed game. | game phases |
| `{GAME_EXE}` | Full path of the start file of the game (`execPath` of the game). | game phases |
| `{EXE_DIR}` | Folder of the start file. | game phases |
| `{PREFIX_PATH}` | Prefix folder of the game. Only if `usesPrefix` is on. | game phases |
| `{HOME}` | Home folder of the user on the device. | always |

## Runtimes

| Placeholder | Value | Available |
|---|---|---|
| `{RUNTIME_PATH_n}` | Folder of the n th runtime of the executor, counted from 0. | always |
| `{DOWNLOADED_ENTITY_n}` | The downloaded file of runtime n, with its own extension. | `ON_RUNTIME_INSTALL` |

There is no `{RUNTIME_PATH}` without a number. It would be ambiguous with several runtimes, so it counts as unknown.

## User

| Placeholder | Value | Available |
|---|---|---|
| `{USER_ID}` | The Fream id of the user (UUID). | always |
| `{USER_NUMID}` | A number derived from the user id. Useful where a program expects a numeric id, for example the Steam id in the Fream Steam Emulator. The same user gets the same number on every device. | always |
| `{USERNAME}` | The name of the user. Has text options, see below. | always |
| `{USER_AVATAR}` | Path of the profile picture of the user as an image file. The file is missing if the user has no picture. Animated pictures become their first frame. | `ON_GAME_START` |
| `{LAUNCH_OPTIONS}` | The arguments from the launch options of the user. | `ON_GAME_START` |

## Lobby and network

| Placeholder | Value | Available |
|---|---|---|
| `{VIRTUAL_IP}` | Own address in the virtual LAN. | connected to a lobby |
| `{VIRTUAL_BROADCAST}` | Broadcast address of the virtual LAN. | connected to a lobby |
| `{LOBBY_NAME}` | Name of the lobby. Has text options. | in a lobby |
| `{LOBBY_HOST_IP}` | Virtual address of the host of the lobby. | in a lobby |
| `{LOBBY_LIST_...}` | A list of the lobby members, see below. | in a lobby |
| `{FREAM_BRIDGE}` | Address of the game bridge for this game, for example for the Fream Steam Emulator. It is set as environment variable `FREAM_BRIDGE={FREAM_BRIDGE}`. | `ON_GAME_START` |

### Member lists

`{LOBBY_LIST_...}` produces one line per lobby member from the fields `IP`, `UUID`, `NUMID` and `NAME`. With one field, only the separator between rows follows.

```
{LOBBY_LIST_IP_"\n"}
```

With several fields, a separator between fields and one between rows follow.

```
{LOBBY_LIST_NUMID_NAME_"="_"\n"}
```

This gives lines like `123456789=alice`. A program that needs a list of the other players, for example a config file of an emulator, can be written with `CREATE_TEXT_FILE`.

## Text options

`{USERNAME}` and `{LOBBY_NAME}` can be adapted to the requirements of a program.

```
{USERNAME_<min>_<max>_"<forbidden>"_"<fill>"}
```

1. Every forbidden character is replaced by `fill`. The default fill is `_`, an empty fill `""` removes the character.
2. A text longer than `max` is cut. `0` means no maximum.
3. A text shorter than `min` is filled up.

`forbidden` corresponds to a character class of a regular expression without brackets, with ranges like `a-z`, single characters and a leading `^` for "everything except". For example, `{USERNAME_1_10_"^a-zA-Z0-9 ._"}` keeps letters, digits, spaces, dots and underscores and cuts after ten characters.

## Own placeholders

With `pathVariables` a plan defines its own placeholders.

```json
"pathVariables": {
  "DATA": "{PREFIX_PATH}/data",
  "CONFIG": "{DATA}/config"
}
```

- Names start with a capital letter and use `A-Z`, `0-9` and `_`.
- They may use built in placeholders and each other, but no cycles. The server checks this when the plan is saved.
- Built in names cannot be redefined.
- They work in all steps and in save entries.

## Allowed in save paths

Save entries only accept `{GAME_DIR}`, `{EXE_DIR}`, `{PREFIX_PATH}`, `{HOME}`, `{USER_ID}` and own path variables. Lobby values, `{GAME_EXE}`, runtime paths and text options are refused by the server, because they change between sessions.

<!-- page nav -->

---

[‹ Execution plans](execution-plans.md) · [Contents](../README.md) · [Cloud saves ›](save-games.md) · [Deutsch](../../de/administration/placeholders.md)
