# Multiplayer, voice chats and Remote Play

Multiplayer, voice chats and Remote Play use the same peer to peer layer in `multiplayer/connection.rs`.

## Connection layer

| Function | Description |
|---|---|
| STUN | Determines public address and port through the STUN servers from the server settings |
| Signaling | Registers at the WebSocket `/api/ws/signaling` and exchanges offers, answers and candidates with other clients |
| Hole punching | Keeps UDP connections open with small keepalive packets |
| Relay | Routes packets as `RELAY_PACKET` through the server when no direct connection is possible |
| Candidates | Addresses from the lobby subnet and from ignored subnets are never offered (`net_config.rs`) |

## Virtual LAN

`virtual_lan.rs` (`MultiplayerManager`) creates the TAP device `fream0` with the address of the lobby member. As this requires root rights once, the client asks through `pkexec`. Ethernet frames from `fream0` go to the peer with the matching destination MAC, broadcasts to all. Incoming frames are written back into `fream0`, so games see a regular network card.

When the member list changes, the server sends `MEMBERS_CHANGED` and the client adjusts its peers. After a change of the lobby subnet, `NETWORK_RECONFIGURED` makes all clients rebuild their LAN.

## Voice chats

`call.rs` records and plays sound through PipeWire (`pacat`). Processing in Rust includes a noise gate with pre and post roll, volume per peer and device selection. Voice packets travel peer to peer. The client checks the rights `call.voice` and `call.screenshare` of the other side using the member list.

## Screen sharing

Screens or windows are shared through the desktop portal. As the portal token is stored, the source only has to be selected once. The capture helper `fream-capture` encodes H.264, with MJPEG as fallback. The viewer receives the frames through a local WebSocket and decodes them with the WebCodecs `VideoDecoder` of the web view. Every share writes a log on both devices to `<storage>/Client/logs/stream/`.

### Input of viewers

The streamer decides per viewer whether controller, keyboard and mouse input is accepted. These permissions are part of every status packet `FREAM_SS` of the streamer, sent every 750 ms and right after each change. The viewer only captures what the streamer accepts. A mouse that is not accepted is never locked, and keys stay with the viewer. Streamer and viewer evaluate the permissions with the same function `InputPermissions::of`.

In the viewer window each device can also be switched off for the running session.

| Key | Effect |
|---|---|
| `Ctrl+Alt+M` | Forward or release the mouse |
| `Ctrl+Alt+K` | Forward or release the keyboard |
| `Ctrl+Alt+C` | Forward or stop controllers |
| `Ctrl+Shift+M` | Open the menu |

While input is forwarded, the viewer window shows the delay in the top left corner.

### Black picture

The capture helper checks every source picture and marks a black one with the flag `0x20` in the H.264 frame. The viewer measures the shown picture every 400 ms. If it stays black for more than 1.5 seconds although the streamer reports no black picture, these steps follow one after another.

1. Restart the decoder and request a keyframe.
2. Decode without hardware acceleration. The device remembers this choice for later sessions.
3. Request MJPEG from the streamer. In a voice chat the streamer then switches the share for all viewers and gets a notice.

The same steps apply when the decoder receives frames for three seconds and shows none, and after repeated decoder errors. Until the first picture is shown, the viewer sees the waiting screen with diagnostic data instead of a black area.

While the picture is static, the capture helper sends the last picture again every second. When a viewer requests a picture, it answers right away.

## Remote Play

On the host (`streaming/remote_play.rs`) these steps run.

1. Register the resolution of the viewer, set up the peer to peer tunnel and enable the low latency Wi Fi mode.
2. Start the game in a **gamescope** that is not visible on the host, with resolution and frame rate of the viewer and an own virtual audio output that is not audible on the host.
3. Capture the PipeWire stream of gamescope directly without the portal, as well as the monitor of the audio output.
4. Pass viewer input to virtual devices, with one virtual controller per player and keyboard and mouse through libei. Physical controllers of the host are grabbed exclusively during the session.

The viewer reads controllers natively through evdev instead of the browser. Frames are reassembled from chunks, lost chunks are requested again and stalls are detected (`assembler.rs`). The viewer selects the maximum frame rate, and the quality adapts to the measured connection.

If only the stream ends, for example because the viewer closes its window or the connection drops, the game keeps running invisibly on the host, and a new session continues it. If the game is quit, the session ends too. Each session writes a log per device to `<storage>/Client/logs/stream/`, including counters for every stage of the input path.

## Game bridge

`game_bridge.rs` listens on a random port of `127.0.0.1`. A game receives the address through the placeholder `{FREAM_BRIDGE}` in the execution plan. The protocol is independent of the emulator and transfers one JSON object per line.

| Direction | Message |
|---|---|
| Game to Fream | `hello` with protocol version, game, emulator, user and capabilities |
| Game to Fream | `session` with the current join token |
| Game to Fream | `invite_dialog`, `invite_sent`, `invite_received` |
| Fream to game | `join` with join token and sender |

Only the emulator interprets the join token, Fream passes it on unchanged. Connections with another protocol version or without a game ID are closed. See [Fream Steam Emulator](../steam-emulator/overview.md).

![Game invite through the game bridge](../../diagrams/sequence-game-invite.svg)

<!-- page nav -->

---

[‹ Library, download and launch](library-launch.md) · [Contents](../README.md) · [In game overlay ›](overlay.md) · [Deutsch](../../de/client/multiplayer-streaming.md)
