# In game overlay

The overlay shows Fream on top of a running game, with chat, friends, lobbies, web browser, pinned windows and performance values. It opens with Shift+Tab or the guide button in the middle of the controller by default. Both can be changed in the settings, on the controller also as a combination of up to four buttons.

## Using the controller

While the overlay is open, the client sends the controller navigation to the overlay instead of its own windows.

| Button | Effect |
|---|---|
| D-pad, left stick, A, B, right stick, LT, RT | As in the client, in the bar and the buttons of the overlay or on the page of the window that has the controller |
| Y | Enters the front window or leaves the current one |
| LB, RB | The previous or next open window gets the controller |
| B in the overlay itself | Closes the overlay |
| B in a window | Back, as in the client. With nothing to close and no previous page, the controller goes back to the overlay. |

The window with the controller has a blue frame. The web browser and the pages of plugins themselves cannot be used with the controller.

The setting **Controller only for the overlay**, on by default, locks the controllers while the overlay is open. The client takes exclusive access to the event devices of the controllers (`EVIOCGRAB`), other programs get no input during that time. A game that reads the controller directly as a HID device still gets it. A virtual controller as in Steam would only be needed to lock those games too.

## Structure

To show a window on top of a full screen game, Fream starts games in **gamescope**.

- On a regular desktop the game runs in a nested gamescope window on the screen of the Fream main window.
- If Fream already runs inside a gamescope session, the overlay uses that session.
- Remote Play games run in an invisible gamescope and have no overlay.

The overlay is a **second process of the same program**, started per game with the environment variable `FREAM_OVERLAY_SOCKET`. It shows a transparent full screen window with the route `/overlay`, which gamescope displays on top of the game.

Two Xwayland servers run inside the gamescope session, one for the overlay and one for the game. As a result the game keeps the input focus while the overlay is closed, and full screen games do not minimize when it opens.

## Connection to the client

The overlay acts as a remote interface of the client. Both communicate over a Unix socket with one JSON object per line (`overlay/bridge.rs`). Commands of an overlay page run in the client, the reply comes back the same way, and events of the client are mirrored into the overlay. Overlay pages therefore see the same state as the main window without an own login. Only the overlay process's own commands run in the overlay itself, for example for windows, browser and hotkey. The list is in `src/app.html` and has to match `overlay/app.rs`. Settings like **Controller only for the overlay** therefore apply at once from the overlay's settings window too.

## Modules

| File | Task |
|---|---|
| `overlay/host.rs` | Client side. Defines how a game is launched for the overlay, starts the overlay process and serves its connection. |
| `overlay/app.rs` | Overlay process with window and event loop |
| `overlay/x11.rs` | Marks the window as overlay for gamescope, sets the input focus on opening and restores minimized game windows |
| `overlay/browser.rs` | Web browser with tabs, one web view per tab |
| `overlay/hotkey.rs` | Key combination of modifiers and physical key |
| `overlay/pad_hotkey.rs` | Controller button or button combination. The client reads the controllers and sends `Toggle` to the overlay over the connection when it is pressed. While the overlay is open it sends it the controller navigation and locks the controllers for the game. |
| `system/perf.rs` | CPU, GPU, memory and battery values from the kernel interfaces |
| `system/vkfps.rs` | Vulkan layer of Fream that measures frame times for the FPS display. Built into the client and only active for games with overlay. |
| `system/screen.rs` | Actual resolution of the screen the game starts on |

## Requirements

gamescope must be installed. Without it, games start without overlay. The settings of the client show whether gamescope is installed. If it is missing, they show a note.

<!-- page nav -->

---

[‹ Multiplayer, voice chats and Remote Play](multiplayer-streaming.md) · [Contents](../README.md) · [Plugin host ›](plugin-host.md) · [Deutsch](../../de/client/overlay.md)
