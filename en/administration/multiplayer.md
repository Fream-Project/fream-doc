# Multiplayer and Remote Play

## Lobbies and virtual LAN

Many games only find other players in the local network. Fream provides a virtual LAN over the internet for this purpose. A **lobby** corresponds to such a network in which every member gets its own address.

![Two clients in one lobby](../../diagrams/overview-multiplayer.svg)

1. A user creates a lobby (`multiplayer.create`) and invites friends (`multiplayer.invite`), or friends join (`multiplayer.join`).
2. The server assigns every member an address from the lobby subnet (`multiplayer.lobby-subnet`).
3. When connecting, the client creates the network device `fream0` with this address. The first time, the system asks for the password through polkit.
4. The clients exchange their connection data through the signaling WebSocket of the server and establish direct UDP connections. STUN servers help to determine public addresses.
5. Ethernet frames from `fream0` are transferred between the clients. If no direct connection is possible, the server relays them.

Empty lobbies are deleted automatically. Moderators with `moderation.lobbies.delete` can delete any lobby.

### Lobbies in execution plans

Execution plans can react to the lobby through placeholders such as `{VIRTUAL_IP}`, `{LOBBY_HOST_IP}` and `{LOBBY_LIST_...}`, through `runOn` for host, guest or no lobby, and through the phase `ON_MULTIPLAYER_LOBBY_CHANGE`. See [Execution plans](execution-plans.md) and [Placeholders](placeholders.md).

### Network

- The lobby subnet should not overlap with the home networks of the members.
- Ranges only some members can reach, such as a split tunnel VPN, belong in `multiplayer.p2p-ignored-subnets`.
- Without STUN servers only local addresses and the relay are used.

## Voice and screen sharing

Lobbies offer voice chats (`call.voice`) and screen sharing (`call.screenshare`). Both run peer to peer. As the server does not see this traffic, the clients check the rights of the other side using the member list delivered by the server. The streamer decides per viewer whether controller, keyboard and mouse input is accepted. Viewers only capture this input and can also switch it off with `Ctrl+Alt+C`, `Ctrl+Alt+K` and `Ctrl+Alt+M`.

## Game invites

With the [Fream Steam Emulator](../steam-emulator/overview.md), invites from a game run through Fream. When the player opens the invite function in the game, Fream shows the lobby members in the overlay, or in a window of its own if the overlay is switched off. The invite is delivered as a chat message. When the friend accepts, Fream joins the lobby, connects the LAN and starts the game or passes the invite to the already running game. For this the execution plan must set the environment variable `FREAM_BRIDGE={FREAM_BRIDGE}`.

## Remote Play

Remote Play streams a game from one device (host) to another (viewer). The host runs the game in an invisible gamescope session with the resolution of the viewer. Picture (H.264) and sound go to the viewer, controller, keyboard and mouse input is passed back to the game through virtual devices. The viewer sets the frame rate, and the quality adapts to the connection. If only the stream ends, for example because the viewer closes its window or the connection drops, the game keeps running invisibly on the host. A new Remote Play session then continues it. If the game itself is quit, the session ends too. The host can stop it in its library like any running game.

| Right | Allows |
|---|---|
| `remoteplay.own` | Streaming between own devices, also started from another device |
| `remoteplay.host` | Letting others play on this device |
| `remoteplay.join` | Playing on the device of others |

The host requires gamescope, GStreamer and PipeWire. Each session writes a log per device to `<storage>/Client/logs/stream/`.

<!-- page nav -->

---

[‹ Settings](settings.md) · [Contents](../README.md) · [Managing plugins ›](plugins.md) · [Deutsch](../../de/administration/multiplayer.md)
