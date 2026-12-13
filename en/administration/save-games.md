# Cloud saves

Fream stores saves on the Fream server. Every location on the device whose content should be synced is a **save entry**. Each entry has its own archive in the cloud with its own versions and its own conflict check.

## Save entries

Entries can be defined both on the game and in the execution plan of the executor.

| Field | Meaning |
|---|---|
| `name` | Short name of `a-z`, `0-9`, `_` and `-`, up to 40 characters. Entries are matched by name. |
| `path` | Location on the device. Must start with a placeholder, `..` is not allowed. |
| `kind` | `DIRECTORY` for a folder, `FILE` for a single file |
| `binding` | Defines who shares the archive, see below |
| `shareKey` | Group name for `GROUP` and `GLOBAL` |
| `perDevice` | With `true` every device has its own archive, for example for controller settings. |

Entry on a game

```json
[
  {"name": "saves", "path": "{GAME_DIR}/save", "kind": "DIRECTORY", "binding": "GAME"}
]
```

Entries in a plan for an emulator that keeps all saves in one place

```json
"saveEntries": [
  {"name": "saves", "path": "{PREFIX_PATH}/user/save", "kind": "DIRECTORY", "binding": "GROUP", "shareKey": "emu"},
  {"name": "config", "path": "{PREFIX_PATH}/config.ini", "kind": "FILE", "binding": "GLOBAL", "shareKey": "emu", "perDevice": true}
],
"saveEntriesMode": "REPLACE"
```

## Bindings

| Binding | One archive per |
|---|---|
| `GAME` | Game and entry name, shared by all executors of the game |
| `GROUP` | Game, share key and entry name. Without a share key the executor ID is used as key. |
| `GLOBAL` | Share key and entry name across all games, only in plans |

With `perDevice` the device ID becomes part of the identity as well.

## Entries of plan and game

`saveEntriesMode` in the plan defines how entries are combined. With `MERGE` (default) both lists apply, and a plan entry with the same name replaces the entry of the game. With `REPLACE` only the entries of the plan apply, which suits emulators with a central save folder. Without a selected executor only the entries of the game apply.

## When syncing happens

1. **Before launch**, after `ON_GAME_INSTALL` and before the steps of `ON_GAME_START`. Newer versions from the cloud are downloaded.
2. **After exit**, after `ON_GAME_CLOSE`. Changed local saves are uploaded.
3. **Manually** from the game page.

## Conflicts

A conflict exists when both the local state and the cloud changed since the last sync. Before launch the client asks for a resolution per entry.

| Choice | Effect |
|---|---|
| Local | The local state is kept and uploaded later. |
| Cloud | The state from the cloud is taken over. |
| Skip | The game starts without a decision. Nothing is uploaded after exit, and the conflict stays marked. |

During Remote Play the host forwards the question to the viewer. Without an answer within two minutes, the entry is skipped. If the server cannot be reached, the game starts anyway.

## Versions

Every upload creates a new version. The limit `savegame.history` (default 5) defines how many older versions per archive are kept. On the game page, older versions can be restored, versions can be deleted, versions of other devices can be taken over for per device entries, and archives of unused entries can be removed.

## Safety

The client only writes inside the game folder, the prefix or the home folder and never directly into their root. Entries must not lie inside each other. Downloads are first unpacked next to the target and moved afterwards, so a broken download does not damage existing data.

<!-- page nav -->

---

[‹ Placeholders](placeholders.md) · [Contents](../README.md) · [Users and registration ›](users.md) · [Deutsch](../../de/administration/save-games.md)
