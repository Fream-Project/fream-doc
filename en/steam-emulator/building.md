# Building and using

## Download

The [releases of fream-steam-emulator](https://github.com/Fream-Project/fream-steam-emulator/releases) contain `fream-steam-emulator-<version>.zip` with `steam_api.dll` (32 bit games), `steam_api64.dll` (64 bit games) and the license. Building is only needed for own changes.

## Build

`fream-steam-emulator/fream/build.sh` builds the emulator for Windows games on Linux. It requires git, cmake, gcc and g++ as well as the MinGW cross compilers for 32 and 64 bit with C++ support and static pthread library.

```bash
cd fream-steam-emulator
fream/build.sh               # regular build
fream/build.sh --debug-log   # logs every API call
```

On the first run the script downloads the sources of the dependencies at a fixed commit and builds them statically for both architectures. Subsequent runs reuse them.

| File | Use |
|---|---|
| `out/steam_api.dll` | 32 bit games |
| `out/steam_api64.dll` | 64 bit games |

Both libraries export the same functions as the original. The folders `out/`, `.build/`, `proto_gen/` and `third-party/` are not part of the repository.

## Use in an executor

1. Upload the zip from the release or the built libraries as runtime, for example as a zip with both files.
2. Create an executor with a compatibility layer and this runtime.
3. In the execution plan, copy the matching library into the game folder in `ON_GAME_START`.
4. Write the settings of the emulator with `CREATE_TEXT_FILE`, with name (`{USERNAME}` with suitable text options), ID (`{USER_NUMID}`) and the lobby members as broadcast targets (`{LOBBY_LIST_IP_"\n"}`).
5. Copy `{USER_AVATAR}` as account picture if present and enable the picture in the settings.
6. Set the environment variable `FREAM_BRIDGE={FREAM_BRIDGE}`.
7. Add a save entry for the data folder of the emulator so that its saves are synced.

Plan steps run without a shell. Conditions such as "copy the picture only if it exists" are therefore implemented with `sh -c "..."`.

## Replace on installation

A plugin that installs games can put the libraries into a game right away. It replaces `steam_api.dll` and `steam_api64.dll` of the installed game by those of the emulator runtime and keeps the originals as `<name>.original`. The settings of the emulator still come from the execution plan at the start of the game.

## Verification

After launching a game from Fream, the terminal of the client shows a line of this form.

```
[GameBridge] game <id> connected (<emulator>, ...)
```

If it is missing, the game folder does not contain the Fream library or the plan does not set `FREAM_BRIDGE`.

<!-- page nav -->

---

[‹ Fream changes](changes.md) · [Contents](../README.md) · [License ›](../project/license.md) · [Deutsch](../../de/steam-emulator/building.md)
