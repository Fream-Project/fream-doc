# Client-Teile

Der Client-Teil eines Plugins liegt im Ordner `fream-client/` der Jar und wird durch die Datei `plugin.json` beschrieben. Ein Plugin mit Servercode deklariert ihn im Deskriptor mit `.clientBundle("plugin.json", required)`. Ein Plugin ohne Servercode nutzt `type=client` in seinem Manifest.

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

| Feld | Bedeutung |
|---|---|
| `level` | `sandbox`, `theme`, `ui` oder `native`. Siehe [Was Plugins können](overview.md). |
| `title` | Name in der Navigation und den Einstellungen, pro Sprache. |
| `pages` | Seiten pro Andockstelle, siehe unten. |
| `theme` | CSS-Datei für den ganzen Client. Ab Stufe theme. |
| `script` | ES-Modul, das im Client läuft. Ab Stufe ui. |
| `native` | Programm pro Plattform. Stufe native. |
| `network` | Origins ohne Pfad, die das Plugin erreichen darf. `*` erlaubt jede Adresse, eine leere Liste keine. |

Der ganze Client-Teil darf standardmäßig bis zu 50 MB groß sein, einstellbar mit `plugin_client_max_mb`.

## Andockstellen für Seiten

| Slot | Wo | Kontext in `fream.info` |
|---|---|---|
| `page` | Eigener Eintrag in der Navigation, öffnet eine ganze Seite. | |
| `gamePanel` | Ein Panel auf Spielseiten in Katalog und Bibliothek. | `gameId`, `view` |
| `settings` | Ein Abschnitt in den Einstellungen unter "Plugins". | |
| `overlay` | Ein Fenster im Overlay im Spiel. | |
| `background` | Unsichtbar, läuft, solange das Plugin aktiv ist. Zum Beispiel, um auf Nachrichten zu reagieren. | |

## Das SDK

Die Datei `fream-plugin-sdk.js` aus `fream-example-plugin/src/main/resources/fream-client/` wird in den eigenen Ordner kopiert und in jeder Seite eingebunden.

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

| Aufruf | Zweck |
|---|---|
| `fream.info` | Plugin-ID, Version, Slot, Kontext, Sprache, Nutzer, Theme-Werte. |
| `fream.api(path, {method, body})` | Das eigene Backend unter `/api/plugins/<id><path>`, mit dem Login des Nutzers. Der Token bleibt im Client. |
| `fream.http(url, {method, headers, body})` | Jede Adresse aus `network`. |
| `fream.hasPermission(key)` | Ob der Nutzer ein Recht hat. |
| `fream.settings.get(scope)`, `fream.settings.set(scope, object)` | Einstellungen pro `user` (auf dem Server gespeichert) oder pro `device`. |
| `fream.toast(title, body)` | Eine Benachrichtigung im Client. |
| `fream.navigate(target)` | Die eigene Seite oder eine Route des Clients öffnen. |
| `fream.on('message', fn)` | Nachrichten, die das Backend mit `PluginMessenger` schickt. |
| `fream.native.start()`, `.send(value)`, `.stop()`, `fream.on('native', fn)` | Das eigene Programm, nur Stufe native. |

## Gestaltung

Der Client setzt seine Designwerte als CSS-Variablen wie `--fream-bg`, `--fream-text` und `--fream-accent` auf `:root` jeder Plugin-Seite. Plugins, die diese Variablen verwenden, passen sich jedem Theme an.

## Sicherheitsmodell

- Seiten laufen in abgeschotteten Frames mit eigenem Origin. Sie können keine Client-Commands aufrufen und sehen nie den Token.
- Eine Content Security Policy aus `network` blockiert jede andere Adresse. `fream.http` prüft dieselbe Liste.
- Jeder Nutzer bestätigt jede Version. Der Dialog zeigt Stufe, Seiten, Netzwerkziele und Rechte.
- Ein als Pflicht markiertes Plugin (`clientRequired`) lässt sich nicht ablehnen.

<!-- page nav -->

---

[‹ Server-Plugins](server-plugins.md) · [Inhalt](../README.md) · [Stufen ui und native ›](ui-native.md) · [English](../../en/plugins/client-plugins.md)
