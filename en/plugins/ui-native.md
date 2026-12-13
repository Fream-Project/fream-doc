# Levels ui and native

The levels `ui` and `native` give a plugin full access to the client. Like every plugin they are loaded when the jar is signed by a trusted key or the admin confirms it. A signature is recommended, so admins and users can see where the plugin comes from.

## Level ui

`plugin.json` specifies an ES module.

```json
{
  "level": "ui",
  "title": {"en": "Example UI", "de": "Beispiel UI"},
  "script": "ui.js",
  "network": []
}
```

The module exports `activate`, which the client calls in every window. `fream.info.window` identifies the window.

```js
export async function activate(fream) {
    if (fream.info.window !== 'main') return;

    // a box at the top of the library
    fream.areas.add('library.top', (el) => {
        el.textContent = 'Hello from a plugin';
    });

    // an entry in the navigation
    fream.nav.add({ label: 'My tool', href: '/screens/settings' });

    // mark notifications, return null to swallow one
    fream.notifications.intercept((n) => ({ ...n, action: '[Tool] ' + n.action }));

    // optional: own cleanup
    return () => {};
}
```

### Docking points

| Call | Effect |
|---|---|
| `fream.areas.add(name, mount)` | Insert into a named area. `mount(el, ctx)` fills the element and may return a cleanup function. |
| `fream.pages.replace(route, mount)` | Replace a whole page. `route` is the route id of SvelteKit, for example `/screens/library/game/[id]`. `ctx.params` holds the parameters. |
| `fream.notifications.intercept(fn)` | Change or swallow notifications. |
| `fream.theme.set(vars)` | Set design variables, for example `{'--fream-accent': '#f0a030'}`. |
| `fream.nav.add({label, href})` | Add a navigation entry. |

Available areas are `navbar.end` (in the navigation bar between Quick Connect and Logout, buttons with the class `server-btn` look like their neighbours there), `footer.end`, `catalog.top`, `catalog.game.bottom`, `library.top`, `library.game.top`, `library.game.bottom`, `profile.top`, `profile.edit.media`, `settings.top`, `downloads.top`, `chat.top`.

`profile.edit.media` sits in the profile editor next to the upload button of every media slot. Its context describes the slot and uploads files as if the user had picked them, with the same checks and the same display.

| Context | Content |
|---|---|
| `slot` | `picture`, `frame`, `background` or `card-background` |
| `formats()` | MIME types the server accepts for the slot |
| `maxSizeMb()` | Largest file in MB, `-1` without a limit |
| `busy()` | An upload of the page is running |
| `use(file)` | Uploads the file into the slot and returns `{ok, error}` |

Everything registered through these points is undone when the plugin stops. Changes outside the docking points are possible but may break with updates of Fream.

### More calls

| Call | Purpose |
|---|---|
| `fream.api(path)` | The own backend. |
| `fream.http(url, options)` | External addresses from `network` of plugin.json through the client core, without CORS. Returns `status`, `headers`, `body` as text for textual formats and always `bodyBase64`, also for pictures and videos. |
| `fream.server.request(path)` | Any endpoint of the Fream API with the login of the user. |
| `fream.invoke(command, args)` | Any command of the client core. |
| `fream.settings`, `fream.toast`, `fream.navigate`, `fream.on('message')` | Like in the SDK. |
| `fream.file(name)` | URL of a file of the plugin. |

### Crash guard

If `activate` crashes the client or blocks it for more than ten seconds, the client skips the plugin at the next start. The settings show this state and offer another attempt. With `--safe-mode` the client starts without any ui or native plugins.

## Level native

A native plugin ships one program per platform.

```json
{
  "level": "native",
  "title": {"en": "Example Native", "de": "Beispiel Native"},
  "script": "ui.js",
  "native": {
    "linux-x86_64": "bin/helper",
    "linux-aarch64": "bin/helper-arm"
  },
  "network": []
}
```

Supported platforms are `linux-x86_64`, `linux-aarch64`, `windows-x86_64`, `windows-aarch64`, `macos-x86_64`, `macos-aarch64`. A program may be up to 40 MB by default, set by `plugin_native_max_mb`.

### Protocol

The program reads one JSON value per line on stdin and writes one JSON value per line on stdout, with at most 1 MB per line. Output on stderr goes to `stderr.log` in the data folder.

```sh
#!/bin/sh
echo '{"type":"ready"}'
while IFS= read -r line; do
    case "$line" in
        *'"ping"'*) echo '{"type":"pong"}' ;;
        *'"quit"'*) exit 0 ;;
    esac
done
```

Counterpart in the module

```js
export async function activate(fream) {
    if (!fream.native.available) return;      // only the main window runs programs
    fream.native.on((message) => console.log(message));
    fream.native.onExit(() => console.log('helper stopped'));
    await fream.native.start();
    await fream.native.send({ type: 'ping' });
}
```

### Rules

- The program starts only when the plugin asks, never by itself.
- The server sends the SHA256 of every program. The client starts only exactly that file.
- The working directory is the data folder of the plugin in `FREAM_PLUGIN_DATA`, the ID is in `FREAM_PLUGIN_ID`.
- The program ends when the plugin stops or the client exits.
- Users can always decline or switch off native programs, also of required plugins.

<!-- page nav -->

---

[‹ Client parts](client-plugins.md) · [Contents](../README.md) · [Signing and distribution ›](signing-distribution.md) · [Deutsch](../../de/plugins/ui-native.md)
