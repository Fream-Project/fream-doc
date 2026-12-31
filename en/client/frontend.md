# Frontend (SvelteKit)

The frontend is a SvelteKit 3 app with Svelte 5 in single page mode (`adapter-static` with `index.html` as fallback). Tauri loads it into a web view. In development Vite serves it with hot reload on port 1420.

The SvelteKit configuration lives in `vite.config.js` as options of `sveltekit(...)`. Modules from `src/lib` are imported through `#lib` with their file extension, for example `#lib/api.ts` or `#lib/components/Navbar.svelte`. The mapping is in the `imports` field of `package.json`. The state of the current page comes from `page` in `$app/state`. Components with `$:` statements copy path or parameters into a variable of their own after every navigation, because `$:` does not notice changes to `page`.

## Routes

| Route | Page |
|---|---|
| `/` | Start page, forwards to login or library |
| `/screens/authentication` | Server address, login, registration, SSO, Quick Connect. |
| `/screens/catalog`, `/screens/catalog/game/[id]` | Catalog of the server and game details. |
| `/screens/library`, `/screens/library/game/[id]` | Own library and game page with install, launch, executor, launch options, saves and Remote Play |
| `/screens/downloads` | Download manager. |
| `/screens/chat` | Chats. Also shown in its own window. |
| `/screens/multiplayer` | Lobbies. Also shown in its own window. |
| `/screens/game-invite` | Pick lobby members for a game invite. |
| `/screens/notification` | Notifications. |
| `/screens/profile/me`, `/screens/profile/[id]`, `/screens/profile/edit` | Profiles. |
| `/screens/settings`, `.../executors`, `.../runtime` | Settings, local executor and runtime manager. |
| `/screens/plugin/[id]` | Own page of a plugin. |
| `/overlay` | The page of the overlay process. |

If the server cannot be reached, catalog, library, game pages and profiles show a connection error with a **Retry** button instead of an endless loading indicator. If switching to another profile fails, the profile shown so far disappears so it does not stay visible under the new address.

At start-up the root layout checks the stored login with `GET /api/auth/validate`. If the token is missing, expired or refused by the server with 401 or 403, the client deletes it and opens the login page. If the server cannot be reached or answers with another error, the login is kept and the pages show the connection error until a new try succeeds. The start page `/` forwards to the catalog with a token and to the login without one.

The root layout (`routes/+layout.svelte`) contains the elements shared by all pages, such as title bar, toasts, user cards, save conflict dialog, plugin host, consent dialogs and controller navigation.

## Library code

| Folder or file | Content |
|---|---|
| `lib/api.ts` | Server address and token, login and the most used API calls. |
| `lib/api/` | API calls of devices, messaging and multiplayer. |
| `lib/tauri/` | Typed wrappers around the commands of the core, for example `library.ts`. `scope.ts` builds the scope of a library from storage folder, server and user, which every library command expects. |
| `lib/stores/` | Svelte stores for library, downloads, filters, pagination and `permissionStore` |
| `lib/components/` | Shared components such as navigation, chat, comments, save manager, dialogs and user cards, with sub folders for overlay, stream and plugins |
| `lib/stream/` | Client of the stream viewer, codec and input preferences, pad mapping. |
| `lib/plugins/` | Hosting of plugin client parts, see [Plugin host](plugin-host.md). |
| `lib/dialogs.ts` | Central questions and notices, reachable with the controller. |
| `lib/i18n/` | `de.json` and `en.json`. |

## Rights in the interface

`permissionStore` loads `GET /api/user/permissions` after the login and on changes. Components ask `$can('game.download')` and hide what the user may not do. The server checks every request anyway. A download that cannot start or stops with an error shows its reason below the buttons of the game (a refusal of the server with 403 as the missing right).

## Texts

Every visible text, including tooltips, titles and labels for screen readers, comes from `lib/i18n/de.json` and `en.json` through svelte i18n.

## Controller navigation

The core reads controllers natively and sends `fream://pad-nav` events to the focused window. `lib/padNav.ts` moves a focus across the page.

- D pad and left stick move to the nearest control in that direction.
- A activates, B goes back or closes a dialog, Y closes the chat or multiplayer window.

## Diagnostics

`lib/uiDiagnostics.ts` notices when the interface is blocked longer than 250 ms and writes a line into the terminal log of the client through the command `ui_log`.

<!-- page nav -->

---

[‹ Structure](overview.md) · [Contents](../README.md) · [Core (Rust) ›](rust-core.md) · [Deutsch](../../de/client/frontend.md)
