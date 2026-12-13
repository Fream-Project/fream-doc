# Example execution plans

[Deutsch](README.de.md) · [Execution plans](../../en/administration/execution-plans.md)

A new executor can be imported under **Game Executors**. For this, link the runtimes in the order its `_comment` names and adjust it to your own environment. See [Execution plans](../../en/administration/execution-plans.md).

> **Note**
>
> Fream is not meant for pirated copies. Players should only play their own games and use keys or firmware only from their own devices. The Fream Steam Emulator does not remove any copy protection, it only replaces the Steam API. Games that expect Steam start on Fream with it. The copy protection of Steam cannot be bypassed with the Fream Steam Emulator.

| File | For | Runtimes |
|---|---|---|
| [ge-proton-10-6.json](ge-proton-10-6.json) | Windows games without Steam, started by Proton | 0 `GE-Proton10-6` |
| [fream-steam-emulator-ge-proton-10-6.json](fream-steam-emulator-ge-proton-10-6.json) | Windows games with the Fream Steam Emulator, started by Proton | 0 `GE-Proton10-6` |
| [fream-steam-emulator-umu-ge-proton-10-6.json](fream-steam-emulator-umu-ge-proton-10-6.json) | The same, started by umu inside a container runtime | 0 `GE-Proton10-6`, 1 `umu-launcher` |
| [melonds.json](melonds.json) | Games of the emulator melonDS | 0 melonDS 1.1 |
| [ryujinx.json](ryujinx.json) | Games of the emulator Ryujinx | 0 Ryujinx, 1 `prod.keys`, 2 firmware |
| [azahar.json](azahar.json) | Games of the emulator Azahar | 0 Azahar |

## Proton

Runtime 0 is the release archive `GE-Proton10-6.tar.gz`. The plan unpacks it once, creates a prefix per game on installation and starts the game with `proton run`. It suits Windows games that do not need Steam, for example DRM free games.

- **Path variables** name the Windows folders inside the prefix, for example `{DOCUMENTS}`, `{APPDATA}` or `{SAVED_GAMES}`.
- **Save entries** are not part of the plan. Every game names its own, for example `{APPDATA}/Teeworlds`.

## Fream Steam Emulator with Proton

Runtime 0 is `GE-Proton10-6.tar.gz` again. The plan extends the Proton plan with the steps for the Fream Steam Emulator.

- **Path variables** as in the Proton plan. A save entry of a game then only names a path like `{DOCUMENTS}/My Games/Game A`.
- **Save entry `steam-emu`** is added to the entries of the game. It synchronises `{APPDATA}/GSE Saves`, where the emulator keeps achievements, statistics and the cloud files of the game.
- **On every start** the plan writes the Fream name and ID of the player, the Fream profile picture and the addresses of the lobby into the folder `settings` of the emulator, so the games of a lobby find each other. The folder is deleted when the game ends and is never uploaded.

The Steam libraries of the game have to be replaced by those of the Fream Steam Emulator. See [Fream Steam Emulator](../../en/steam-emulator/overview.md).

## Fream Steam Emulator with umu

Runtime 0 is again `GE-Proton10-6.tar.gz`, runtime 1 the `.tar` archive of `umu-launcher` from the repository `Open-Wine-Components/umu-launcher`. umu starts Proton inside a container runtime, which brings 32 bit libraries such as FreeType itself. The device then only needs the 32 bit graphics driver.

- umu downloads the container runtime of about 800 MB into the runtime folder. The plan does this already on installation, so the first start does not wait.
- `GAMEID` is `umu-0`, so `PROTON_LOG=1` in the launch options writes a log.
- `WINEPREFIX` is the prefix folder itself. Prefixes created with the Proton plan keep working.
- umu needs Python 3.10 or newer on the device.

Everything else is like the Proton plan. See [Windows games with umu](../../en/administration/execution-plans.md#windows-games-with-umu).

## melonDS

Runtime 0 is the zip archive `melonDS-1.1-appimage-x86_64.zip` from the releases of `melonDS-emu/melonDS`, uploaded as it is. melonDS uses its own free BIOS, so no files from a device are needed.

- **Saves** lie in `{PREFIX_PATH}/saves` and are shared by every melonDS executor of a game (group key `melonds`). The configuration with the controls is kept per device for all melonDS games.
- **Multiplayer** works over the local wireless play of the games. One player chooses **Multiplayer > Host LAN game**, the others **Multiplayer > Join LAN game** and pick the host from the list, or connect directly to its address. The player name is the Fream name. Then the game is played as in local play.

## Ryubing

The plan was tested with Ryubing 1.3.3. Its Linux build `ryujinx-1.3.3-linux_x64.tar.gz` is uploaded as runtime 0. Runtime 1 is the file `prod.keys` of the player's own device, runtime 2 the firmware of that device as `.tar.gz` or `.zip` of its NCA files. The plan unpacks it once when the runtime is downloaded into its folder `firmware` and copies the NCA files into the prefix of a game when it is installed.

- **Every game** gets its own data folder `{PREFIX_PATH}` with configuration, keys, firmware, saves and profile.
- **The profile name** is the Fream name, 1 to 10 characters. The profile ID stays the same, so the saves stay too.
- **Updates and DLC** lie next to the game file or in folders below it, for example `Updates` and `DLC`. The script `fream-ryujinx-content.py` registers them before every start. Without Python 3 on the device they are skipped.
- **Multiplayer** runs in a lobby in the mode `ldn_mitm` on the network interface of the Fream LAN. The games find each other by UDP broadcast on port 11452. No server and no dialog are needed, in the game choose local play, the host creates the group and the others join.
- **Controllers** start with the keyboard as player 1. Set the controller once per device under **Options > Settings > Input**. F4 opens the menu in fullscreen.
- **Cloud saves** replace the entries of the game. `saves` is `bis/user`, shared by every Ryujinx executor of the game (group key `ryujinx`). `config` is `Config.json`, one configuration with the controllers per device for all Ryujinx games.
- `Config.json` is written for Ryubing 1.3.3.

## Azahar

Runtime 0 is `azahar.AppImage` from the releases of `azahar-emu/azahar`. Tested with version 2127.0.1.

- **Game files** that are decrypted start directly. Decrypted CIA packages are installed into the prefix when the game is installed, the base game, updates and DLC, every package below the game folder. Azahar refuses encrypted packages unless the AES keys of the player's own device lie in `{PREFIX_PATH}/data/azahar-emu/sysdata/aes_keys.txt`.
- **Saves** of the started game are linked to `{PREFIX_PATH}/saves`, its extra data to `{PREFIX_PATH}/extdata`. Both are shared by every Azahar executor of the game (group key `azahar`), the configuration is kept per device. Azahar creates the folder of its virtual SD card on its first start. A game file that was not installed as a package is therefore linked from the second start on, its saves of the first start are taken over then.
- **Multiplayer** uses the local wireless play of the games. The lobby host runs the room server of Azahar in the background (port 24872). Direct Connect is filled in with the address of the host and the Fream name of every player. In the game press Ctrl+Shift+C, or open **Multiplayer > Direct Connect**, and connect, the host too. Then the games find each other as in local play.
