# Fream Steam Emulator

Many Windows games communicate with the Steam client through the Steam API, for example for player names, friends, lobbies and invites. As no Steam client runs in Fream, the **Fream Steam Emulator** answers these calls and connects the functions relevant for playing together with Fream.

## Origin

The Fream Steam Emulator is a **fork of gbe_fork**, an open source emulator of the Steam API. gbe_fork provides the emulated interfaces, including user, friends, matchmaking, networking and stats. Fream keeps the emulator largely unchanged and only adds the integration with Fream. Base commit and list of changes are in `fream-steam-emulator/fream/UPSTREAM`.

gbe_fork is licensed under the **LGPL 3.0**, which also applies to the Fream Steam Emulator. See [License](../project/license.md).

## Use in Fream

| Function | Implementation |
|---|---|
| Player name and ID | The execution plan writes the Fream user name and `{USER_NUMID}` into the settings of the emulator. A user has the same ID on all devices. |
| Finding other players | Lobby members are in the same virtual LAN, where the emulators find each other. |
| Invites | Invites from the game run through the Fream game bridge into the Fream chat, accepted invites back into the game. |
| Profile pictures | The Fream profile picture appears as the picture of the player in the game. |

## Integration

The emulator is integrated like any other runtime, usually together with a compatibility layer.

1. `ON_GAME_START` copies the emulator into the game folder and writes its settings with name, ID, avatar and the addresses of the lobby members.
2. The plan sets the environment variable `FREAM_BRIDGE={FREAM_BRIDGE}`, through which the emulator connects to the game bridge of the client.
3. The game starts and communicates with the emulator as with the Steam client.

The additions of the fork are described in [Fream changes](changes.md), the build in [Building and using](building.md).

<!-- page nav -->

---

[‹ The example plugins](../plugins/examples.md) · [Contents](../README.md) · [Fream changes ›](changes.md) · [Deutsch](../../de/steam-emulator/overview.md)
