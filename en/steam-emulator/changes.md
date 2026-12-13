# Fream changes

Compared to gbe_fork, the Fream Steam Emulator contains the following changes. The remaining code corresponds to the original.

## Game bridge client

The new files `dll/fream_bridge.cpp` and `dll/dll/fream_bridge.h` connect the emulator to the game bridge of the Fream client.

- The integration is only active if the environment of the game contains `FREAM_BRIDGE=<host>:<port>/<game id>`. Otherwise the emulator behaves like gbe_fork.
- The connection runs over TCP with protocol version 1 and one JSON object per line.
- `hello` reports protocol version, game ID, emulator, own ID and capabilities.
- `session` reports the current join token when a lobby is opened or left.
- `join` from Fream is passed to the game on the callback thread of the game.

The join token is a JSON object with lobby ID and connect string of the game. Fream does not evaluate it and only carries it from the inviting to the invited emulator.

## Invites

The changes affect `dll/steam_friends.cpp` and `dll/steam_matchmaking.cpp`.

| Situation | gbe_fork | Fream build |
|---|---|---|
| Game opens its invite dialog | Overlay of the emulator or automatic sending | Sends `invite_dialog`, Fream opens a window with the lobby members. |
| Game invites a player | Invite within the emulator network | Additionally sends `invite_sent`, Fream delivers the invite in the chat. |
| Invite arrives | Immediate join | Sends `invite_received`, Fream asks the player and sends `join` on acceptance. |
| Fream sends `join` | | The game receives the matching join callback, with connect string as rich presence join, otherwise as lobby join. |

## Friends

The emulator reports new friends with the flags for name and "came online", as some games only add friends on this event. Friends leaving the session are reported as "went offline".

## Profile pictures

If a friend message contains a picture, the emulator stores the picture first and then reports the flag for a changed avatar in addition to name and state. Games that only reload pictures on this flag thereby show the Fream profile picture. The client provides the picture through `{USER_AVATAR}`, and the plan copies it into the settings folder of the emulator.

## MinGW compatibility

The Fream build is compiled on Linux with MinGW instead of MSVC. Two differences in the binary interface caused crashes in 32 bit games with C++ interfaces. Both are fixed for MinGW builds only, MSVC builds remain unchanged.

1. **Returning structures.** MSVC returns every structure from a member function through a hidden pointer after `this`, GCC returns small structures in registers. The SDK headers use the macro `STEAM_STRUCT_RETURN_VIRTUAL` with matching overloads for this, internal calls use `STEAM_STRUCT_RETURN_CALL`.
2. **Order of overloaded methods in the vtable.** MSVC groups overloaded virtual methods at the position of the first one and in reverse declaration order. The script `fream/msvc_overload_order.py` brings the SDK headers into this order for MinGW and covers 79 groups.

## Build

`fream/build.sh` builds the emulator using system tools only, see [Building and using](building.md). With `--debug-log` the emulator logs every API call to a file next to the library, which helped analyze the problems above.

<!-- page nav -->

---

[‹ Overview](overview.md) · [Contents](../README.md) · [Building and using ›](building.md) · [Deutsch](../../de/steam-emulator/changes.md)
