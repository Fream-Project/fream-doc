# Client parts

The client part of a plugin lives in the folder `fream-client/` of the jar and is described by the file `plugin.json`. A plugin with server code declares it in the descriptor with `.clientBundle("plugin.json", required)`. A plugin without server code uses `type=client` in its manifest.

## plugin.json

```json
{
  "level": "sandbox",
  "title": {"en": "Example", "de": "Beispiel"},
  "pages": {
    "page": "page.html",
    "gamePanel": "game.html",
    "settings": "settings.html",
    "overlay": "page.html",
    "background": "background.html"
  },
  "theme": "theme.css",
  "network": ["https://api.example.org"]
}
```

| Field | Meaning |
|---|---|
| `level` | `sandbox`, `theme`, `ui` or `native`. See [What plugins can do](overview.md). |
| `title` | Name in the navigation and the settings, per language. |
| `pages` | Pages per docking place, see below. |
| `theme` | CSS file for the whole client. Level theme or higher. |
| `script` | ES module that runs inside the client. Level ui or higher. |
| `native` | Program per platform. Level native. |
| `network` | Origins without path that the plugin may reach. `*` allows every address, an empty list none. |

The whole client part may be up to 50 MB by default, set by `plugin_client_max_mb`.

## Docking places for pages

| Slot | Where | Context in `fream.info` |
|---|---|---|
| `page` | Own entry in the navigation, opens a full page. | |
| `gamePanel` | A panel on game pages of catalog and library. | `gameId`, `view` |
| `settings` | A section in the settings under "Plugins". | |
| `overlay` | A window in the in game overlay. | |
| `background` | Invisible, runs while the plugin is active. For example to react to messages. | |

## The SDK

The file `fream-plugin-sdk.js` from `fream-example-plugin/src/main/resources/fream-client/` is copied into the own folder and included in every page.

```html
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <script src="fream-plugin-sdk.js"></script>
</head>
<body>
  <p id="greeting">...</p>
  <button id="ping">Send me a message</button>
  <script>
    FreamPlugin.connect().then(function (fream) {
      fream.api('/hello').then(function (r) {
        document.getElementById('greeting').textContent = r.json ? r.json.greeting : 'HTTP ' + r.status;
      });
      document.getElementById('ping').onclick = function () {
        fream.api('/ping', { method: 'POST' });
      };
    });
  </script>
</body>
</html>
```

| Call | Purpose |
|---|---|
| `fream.info` | Plugin id, version, slot, context, language, user, theme values. |
| `fream.api(path, {method, body})` | The own backend at `/api/plugins/<id><path>`, with the login of the user. The token stays in the client. |
| `fream.http(url, {method, headers, body})` | Any address from `network`. |
| `fream.hasPermission(key)` | Whether the user has a right. |
| `fream.settings.get(scope)`, `fream.settings.set(scope, object)` | Settings per `user` (stored on the server) or per `device`. |
| `fream.toast(title, body)` | A notification in the client. |
| `fream.navigate(target)` | Open the own page or a route of the client. |
| `fream.on('message', fn)` | Messages the backend sends with `PluginMessenger`. |
| `fream.native.start()`, `.send(value)`, `.stop()`, `fream.on('native', fn)` | The own program, level native only. |

## Styling

The client sets its design values as CSS variables such as `--fream-bg`, `--fream-text` and `--fream-accent` on `:root` of every plugin page. Plugins that use these variables adapt to every theme.

## Security model

- Pages run in sandboxed frames with an own origin. They cannot call client commands and never see the token.
- A Content Security Policy built from `network` blocks every other address. `fream.http` checks the same list.
- Every user confirms every version. The dialog shows level, pages, network targets and rights.
- A plugin marked as required (`clientRequired`) cannot be declined.

<!-- page nav -->

---

[‹ Server plugins](server-plugins.md) · [Contents](../README.md) · [Levels ui and native ›](ui-native.md) · [Deutsch](../../de/plugins/client-plugins.md)
