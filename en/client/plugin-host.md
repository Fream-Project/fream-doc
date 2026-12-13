# Plugin host

The client downloads, verifies and runs the client parts of plugins. Their development is described in [Client parts](../plugins/client-plugins.md).

![How the client runs client parts](../../diagrams/overview-client-plugins.svg)

## Loading

1. After the login `lib/plugins/clientPlugins.ts` loads the plugins the user may use, including their client parts, from `GET /api/plugins`.
2. For each new version key it asks for consent (`PluginConsentDialog`), unless the user already answered for this version. The answer is stored on the server, so it applies to every device.
3. It downloads the zip once per version (`plugin_install`) into `<app local data>/plugins/<server>/<id>/<version key>/`. A progress toast shows larger downloads.
4. Native programs are checked against the SHA256 the server sent. The client starts only exactly that file.

## The protocol for plugin files

Cached files are served through the own scheme `fream-plugin://localhost/<server>/<id>/<version key>/<file>`. Pages of plugins therefore do not run with the origin of the app and cannot call Tauri commands. Each response carries a Content Security Policy built from the `network` list of the plugin. A plugin without network targets can reach nothing outside its own files.

## Sandbox pages

`PluginFrame` shows a page of a plugin in a sandboxed iframe. `PluginSlot` and `PluginArea` place frames at the docking places (own page, game page panel, settings, overlay, background). The page communicates with the client only through `postMessage` (`lib/plugins/bridge.ts`).

- `api` calls the own endpoints of the plugin with the token of the user. The token itself never reaches the page.
- `http` goes through the proxy command `plugin_http`, which checks the target against the `network` list.
- Settings per user (on the server) and per device (local), toasts, navigation, rights checks, messages of the plugin backend.

The SDK file `fream-plugin-sdk.js` wraps this protocol for plugin authors.

## Themes

Plugins of level theme or higher may bring a CSS file. The client loads it into every window and passes design values as CSS variables, for example `--fream-bg` and `--fream-accent`.

## ui modules

`lib/plugins/uiPlugins.ts` imports the module of plugins with level `ui` or `native` into every window and calls `activate(fream)`. Everything a module registers through the docking points is undone when the plugin stops.

| Docking point | Purpose |
|---|---|
| `fream.areas.add(name, mount)` | Insert content into a named area, for example `library.top` or `navbar.end`. |
| `fream.pages.replace(route, mount)` | Replace a whole page, by its route id. |
| `fream.notifications.intercept(fn)` | Change or swallow notifications. |
| `fream.theme.set(vars)` | Set design variables. |
| `fream.nav.add(entry)` | Add a navigation entry. |

**Crash guard.** If the activation of a module crashed the client or blocked it for more than ten seconds, the module is skipped at the next start. The settings show it, and the user can try again. A new version is tried again by itself. `--safe-mode` starts without any ui or native module.

## Notifications of plugins

The main window shows notifications that server plugins send with `PluginNotifier` like its own notifications. They arrive live as system message `NOTIFICATION`. In addition the client fetches `GET /api/notifications` at the start, every minute and when the window gets the focus, so the ones that arrived while the client was off appear too. Each one is shown once and then confirmed with `DELETE /api/notifications/{id}`. `pluginNotificationFormat.ts` chooses the text of the language and allows only links to pages below `/screens/`, `pluginNotifications.ts` fetches and confirms.

## Native programs

`plugins/native.rs` (`NativeHost`) starts the program of a plugin only when the plugin asks and the user accepted that version.

- Working directory is the own data folder of the plugin (`FREAM_PLUGIN_DATA`). `FREAM_PLUGIN_ID` names the plugin.
- The protocol transfers one JSON value per line on stdin and stdout, at most 1 MB per line. Answers reach the module as event `fream://plugin-native`.
- stderr goes to `stderr.log` in the data folder.
- The program ends when the plugin stops or the client exits. It only runs for the main window.

<!-- page nav -->

---

[‹ In game overlay](overlay.md) · [Contents](../README.md) · [Module diagrams ›](diagrams.md) · [Deutsch](../../de/client/plugin-host.md)
