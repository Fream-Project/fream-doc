# Features

## features.multiplayer

Lobbies as virtual networks, and the signaling for all peer to peer connections.

| Class | Task |
|---|---|
| `VirtualNetwork`, `VirtualNetworkMember` | A lobby with host, address range and members with address and MAC. |
| `VirtualNetworkService` | Create, join, invite, leave, delete. Joins of the same lobby are serialised, so two players never get the same address. Empty lobbies are deleted. |
| `MultiplayerSettings` | Lobby subnet, ignored subnets, STUN servers, forced relay. With validation. |
| `Ipv4Subnet` | Parses and splits address ranges. |
| `SignalingWebSocketHandler` | The WebSocket `/api/ws/signaling`. |
| `SignalingSessionManager` | Open signaling sessions by identity. |
| `SignalingAuthHandshakeInterceptor` | Checks the token at the handshake. |
| `LobbyMembersChangedEvent`, `LobbySubnetChangedEvent` | Tell connected clients about changes. |

### Signaling protocol

Clients send `REGISTER`, `BYE`, `OFFER`, `ANSWER`, `ICE_CANDIDATE`, `RELAY_PACKET` and `BROADCAST_CHAT`. The server also sends `PEER_ONLINE`, `PEER_OFFLINE`, `MEMBERS_CHANGED` and `NETWORK_RECONFIGURED`.

The sender of each message is the identity its session registered with, checked against the token. A field `senderId` written by the client is ignored. Messages only reach sessions of the same lobby or Remote Play session. `RELAY_PACKET` carries data when no direct connection works.

![Package features.multiplayer](../../diagrams/backend-features-multiplayer.svg)

## features.savegamesynchro

Cloud saves on the server side. The client does the real sync, the server stores versions.

| Class | Task |
|---|---|
| `SaveSlot` | Identity of one archive from binding, game, share key, entry name and device |
| `SaveGame`, `SaveGameEntity` | One version of an archive, stored as medium. Table `save_archive`. |
| `SaveGameService` | Upload, list, restore, delete, history limit per role. Refuses an upload of another kind than the archive has. |
| `SaveGameController` | The endpoints below `/api/user/save-game`. |

![Package features.savegamesynchro](../../diagrams/backend-features-savegamesynchro.svg)

### features.savegamesynchro.entry

The save entries of games and plans. `SaveConfigValidator` checks entries and path variables on saving a game or plan for names, kinds, allowed placeholders and cycles. `SavePlaceholders` lists the placeholders of the client. The list must match the client.

![Package features.savegamesynchro.entry](../../diagrams/backend-features-savegamesynchro-entry.svg)

## features.ytdownloader

Downloads trailer videos of games from a video platform with yt-dlp when an admin adds them, so they are stored on the server like any other medium.

![Package features.ytdownloader](../../diagrams/backend-features-ytdownloader.svg)

<!-- page nav -->

---

[‹ Users and social](social-users.md) · [Contents](../README.md) · [Plugin system ›](plugin-system.md) · [Deutsch](../../de/backend/features.md)
