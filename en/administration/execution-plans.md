# Execution plans

An execution plan belongs to an executor and describes the steps the client runs when a game is installed, launched and closed. All games of the executor use the same plan, and placeholders adapt it to each game.

## Structure

```json
{
  "usesPrefix": true,
  "environmentVariables": {
    "TOOL_DATA": "{PREFIX_PATH}/data"
  },
  "pathVariables": {
    "USER_HOME": "{PREFIX_PATH}/data/home"
  },
  "steps": [
    {"phase": "ON_RUNTIME_INSTALL", "type": "UNPACK_ARCHIVE", "commandOrPath": "{DOWNLOADED_ENTITY_0}"},
    {"phase": "ON_GAME_INSTALL", "type": "CREATE_DIRECTORY", "commandOrPath": "{PREFIX_PATH}/data"},
    {"phase": "ON_GAME_START", "type": "EXECUTE_COMMAND",
     "commandOrPath": "\"{RUNTIME_PATH_0}/run\" \"{GAME_EXE}\" {LAUNCH_OPTIONS}",
     "workingDirectory": "{EXE_DIR}"}
  ],
  "saveEntries": [
    {"name": "saves", "path": "{USER_HOME}/saves", "kind": "DIRECTORY", "binding": "GAME"}
  ],
  "saveEntriesMode": "MERGE"
}
```

| Field | Meaning |
|---|---|
| `usesPrefix` | With `true` (default) the client creates a prefix folder per game, available as `{PREFIX_PATH}`. With `false` there is no folder and `{PREFIX_PATH}` is not defined. |
| `environmentVariables` | Variables for every command of the plan. Values may contain placeholders. |
| `pathVariables` | Own placeholders, for example a home folder inside the prefix. They may use each other and the built in placeholders. |
| `steps` | The steps, see below. |
| `saveEntries` | Save entries of the plan, see [Cloud saves](save-games.md). |
| `saveEntriesMode` | With `MERGE` (default) the entries of plan and game apply, with `REPLACE` only those of the plan. |

The server replaces missing fields or `null` with their defaults. Variables, steps and save entries are then empty.

## Phases

| Phase | When |
|---|---|
| `ON_RUNTIME_INSTALL` | After a runtime of the executor was downloaded. |
| `ON_GAME_INSTALL` | Once after the game was installed. If a runtime was still missing, at the first start instead. |
| `ON_GAME_START` | At every start. Runs after the cloud saves were downloaded. |
| `ON_MULTIPLAYER_LOBBY_CHANGE` | While the game runs, when the user joins or leaves a lobby. |
| `ON_GAME_CLOSE` | After the game ended. The cloud saves are uploaded after these steps. |
| `ON_GAME_UNINSTALL` | When the game is removed. |
| `ON_RUNTIME_UNINSTALL` | When a runtime is removed. |

## Step types

| Type | `commandOrPath` | Other fields |
|---|---|---|
| `CREATE_DIRECTORY` | Folder to create, with parents. | |
| `DELETE_DIRECTORY` | Folder to delete. Nothing happens if it is missing. | |
| `CREATE_TEXT_FILE` | File to write. Parent folders are created. | `content` with the text, placeholders allowed |
| `UNPACK_ARCHIVE` | Archive to unpack (`.tar`, `.tar.gz`, `.tar.xz`, `.zip`). The kind is detected from the content, not from the extension. | `workingDirectory` as target, default is the runtime folder of the archive |
| `INSTALL_REDISTRIBUTABLE` | Setup file or folder with setup files (`.exe`, `.msi`) that are run one after another. A missing path is skipped, a failing installer only produces a warning. | |
| `EXECUTE_COMMAND` | A command line. | `workingDirectory`, `background`. |

### Commands

Commands are split into words like in a shell, respecting quotes and backslashes. They are **not** run by a shell, so pipes, `&&` and `$VARIABLES` are not available. If needed, call a shell explicitly.

```json
{"phase": "ON_GAME_START", "type": "EXECUTE_COMMAND",
 "commandOrPath": "sh -c \"[ -s '{USER_AVATAR}' ] && cp '{USER_AVATAR}' '{PREFIX_PATH}/avatar.png' || true\""}
```

An exit code other than 0 aborts the phase. The client then shows the end of the error output.

### The start step

The game is the **last** applicable `EXECUTE_COMMAND` in `ON_GAME_START` that is not marked as `background`. The client waits for this process and treats its end as the end of the game. Without such a step the launch stops with an error message.

### Background commands

With `"background": true`, an `EXECUTE_COMMAND` in `ON_GAME_START` starts in parallel to the game without the client waiting for it, for example a local server for the game. When the game ends, Fream stops the program with SIGTERM and after two seconds with SIGKILL. In other phases the flag has no effect.

### Steps that depend on the lobby

`runOn` makes the execution of a step depend on the lobby the user is currently connected to.

| `runOn` | The step runs |
|---|---|
| `ALWAYS` (default) | always |
| `IN_LOBBY` | in a lobby, as host or guest |
| `NO_LOBBY` | outside of any lobby |
| `LOBBY_HOST` | in a lobby the user created |
| `LOBBY_GUEST` | in a lobby of someone else |

This way a plan can start an additional server for the host and run a join command for guests.

## Windows games with umu

A plan can start Proton directly with `proton run`. Proton then uses the libraries of the system, and a 32 bit game needs 32 bit libraries such as FreeType on the device. If the plan starts Proton through `umu-run` instead, the game runs in a container runtime that brings these libraries itself. The device then only needs the 32 bit graphics driver.

The executor links two runtimes for this, Proton as runtime 0 and umu as runtime 1. The runtime source for umu is the repository `Open-Wine-Components/umu-launcher`, whose release contains a `.tar` archive.

```json
{
  "environmentVariables": {
    "WINEPREFIX": "{PREFIX_PATH}",
    "PROTONPATH": "{RUNTIME_PATH_0}/GE-Proton10-6",
    "GAMEID": "umu-0",
    "STORE": "none",
    "UMU_FOLDERS_PATH": "{RUNTIME_PATH_1}/data"
  },
  "steps": [
    {"phase": "ON_RUNTIME_INSTALL", "type": "UNPACK_ARCHIVE", "commandOrPath": "{DOWNLOADED_ENTITY_0}"},
    {"phase": "ON_RUNTIME_INSTALL", "type": "UNPACK_ARCHIVE", "commandOrPath": "{DOWNLOADED_ENTITY_1}",
     "workingDirectory": "{RUNTIME_PATH_1}"},
    {"phase": "ON_GAME_INSTALL", "type": "CREATE_DIRECTORY", "commandOrPath": "{PREFIX_PATH}"},
    {"phase": "ON_GAME_INSTALL", "type": "EXECUTE_COMMAND",
     "commandOrPath": "\"{RUNTIME_PATH_1}/umu/umu-run\" cmd /c exit"},
    {"phase": "ON_GAME_START", "type": "EXECUTE_COMMAND",
     "commandOrPath": "\"{RUNTIME_PATH_1}/umu/umu-run\" \"{GAME_EXE}\" {LAUNCH_OPTIONS}",
     "workingDirectory": "{EXE_DIR}"}
  ]
}
```

| Variable | Meaning |
|---|---|
| `WINEPREFIX` | The prefix folder itself. umu creates `pfx` inside it as a link to the folder, so paths through `{PREFIX_PATH}/pfx` stay valid. Prefixes created earlier with `proton run` keep working. |
| `PROTONPATH` | Folder of the Proton version. |
| `GAMEID` | With `umu-0` umu sets `SteamGameId=0`, so `PROTON_LOG=1` in the launch options writes a log. |
| `UMU_FOLDERS_PATH` | Storage of the container runtime. It is downloaded on the first call, about 800 MB, and shared by all games of the user. |

The step in `ON_GAME_INSTALL` creates the prefix and downloads the container runtime with it, so the first start does not wait for it. umu needs Python 3.10 or newer on the device.

## Launch options of users

Users set launch options per game in the client. They follow the format known from common launchers.

- Without `%command%` the whole text is passed as arguments and is available as `{LAUNCH_OPTIONS}`.
- With `%command%` the text before it defines environment variables (`NAME=value` at the start) and wrapper programs, the text after it becomes `{LAUNCH_OPTIONS}`.

```
TOOL_LOG=1 perf-wrapper %command% -fullscreen
```

In this example `TOOL_LOG=1` is set for the game, the start command runs inside `perf-wrapper`, and `-fullscreen` is passed to the game.

## Examples

Example plans lie in [`examples/execution-plans`](../../examples/execution-plans/README.md), where each plan is explained in detail.

This is how an example plan is used.

1. Download the JSON file.
2. Create the runtimes the plan needs under **Runtimes**.
3. Create a new executor under **Game Executors** and import the plan.
4. Link the runtimes in the order the field `_comment` of the plan names. The number of a runtime is the `n` in `{RUNTIME_PATH_n}`.
5. Adapt the plan to your own environment and link the executor to the games.

| Plan | Use | Runtimes | Explanation |
|---|---|---|---|
| [ge-proton-10-6.json](../../examples/execution-plans/ge-proton-10-6.json) | Windows games without Steam, started by Proton | 0 `GE-Proton10-6` | [Proton](../../examples/execution-plans/README.md#proton) |
| [fream-steam-emulator-ge-proton-10-6.json](../../examples/execution-plans/fream-steam-emulator-ge-proton-10-6.json) | Windows games with the Fream Steam Emulator, started by Proton | 0 `GE-Proton10-6` | [Fream Steam Emulator with Proton](../../examples/execution-plans/README.md#fream-steam-emulator-with-proton) |
| [fream-steam-emulator-umu-ge-proton-10-6.json](../../examples/execution-plans/fream-steam-emulator-umu-ge-proton-10-6.json) | The same, started by umu inside a container runtime | 0 `GE-Proton10-6`, 1 `umu-launcher` | [Fream Steam Emulator with umu](../../examples/execution-plans/README.md#fream-steam-emulator-with-umu) |
| [melonds.json](../../examples/execution-plans/melonds.json) | Games of the emulator melonDS | 0 melonDS 1.1 | [melonDS](../../examples/execution-plans/README.md#melonds) |
| [ryujinx.json](../../examples/execution-plans/ryujinx.json) | Games of the emulator Ryujinx | 0 Ryujinx, 1 `prod.keys`, 2 firmware | [Ryubing](../../examples/execution-plans/README.md#ryubing) |
| [azahar.json](../../examples/execution-plans/azahar.json) | Games of the emulator Azahar | 0 Azahar | [Azahar](../../examples/execution-plans/README.md#azahar) |

Keys and firmware always come from your own device. Fream and the example plans do not bypass any copy protection.

## Errors

If a step fails, the client aborts and reports phase, step number, field and cause. Typical causes are

- an unknown placeholder, with suggestions of similar names
- `{PREFIX_PATH}` used while `usesPrefix` is off
- a runtime index that the executor does not have
- a program that does not exist, or a runtime that is not complete
- a command that failed, with the end of its output
- a file system error

If `ON_GAME_INSTALL` fails, the client removes the incomplete prefix so that the next attempt starts clean. This applies at launch as well as at installation. After a failed installation the first launch repeats the steps and shows the error with phase, step and cause.

## Test a plan

1. Change the plan in the admin panel.
2. Reload the plan in the client under **Settings > Executor Manager**.
3. Launch the game. The client log records every step with `[ExecutionRunner]`.

For experiments a plan can also be changed locally in the client. Local changes are not sent to the server.

<!-- page nav -->

---

[‹ Runtimes](runtimes.md) · [Contents](../README.md) · [Placeholders ›](placeholders.md) · [Deutsch](../../de/administration/execution-plans.md)
