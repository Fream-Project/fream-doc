# Stufen ui und native

Die Stufen `ui` und `native` geben einem Plugin vollen Zugriff auf den Client. Wie jedes Plugin werden sie geladen, wenn die Jar mit einem vertrauenswürdigen Schlüssel signiert ist oder der Admin sie bestätigt. Eine Signatur ist empfohlen, damit Admins und Nutzer sehen, woher das Plugin kommt.

## Stufe ui

In `plugin.json` wird ein ES-Modul angegeben.

```json
{
  "level": "ui",
  "title": {"en": "Example UI", "de": "Beispiel UI"},
  "script": "ui.js",
  "network": []
}
```

Das Modul exportiert `activate`, das der Client in jedem Fenster aufruft. `fream.info.window` gibt das jeweilige Fenster an.

```js
export async function activate(fream) {
    if (fream.info.window !== 'main') return;

    // Kasten oben in der Bibliothek
    fream.areas.add('library.top', (el) => {
        el.textContent = 'Hallo von einem Plugin';
    });

    // Eintrag in der Navigation
    fream.nav.add({ label: 'Mein Werkzeug', href: '/screens/settings' });

    // Benachrichtigungen markieren, null verschluckt eine
    fream.notifications.intercept((n) => ({ ...n, action: '[Werkzeug] ' + n.action }));

    // optional: eigenes Aufräumen
    return () => {};
}
```

### Andockstellen

| Aufruf | Wirkung |
|---|---|
| `fream.areas.add(name, mount)` | In einen benannten Bereich einfügen. `mount(el, ctx)` füllt das Element und darf eine Aufräumfunktion zurückgeben. |
| `fream.pages.replace(route, mount)` | Eine ganze Seite ersetzen. `route` ist die Route ID von SvelteKit, zum Beispiel `/screens/library/game/[id]`. `ctx.params` enthält die Parameter. |
| `fream.notifications.intercept(fn)` | Benachrichtigungen ändern oder verschlucken. |
| `fream.theme.set(vars)` | Designvariablen setzen, zum Beispiel `{'--fream-accent': '#f0a030'}`. |
| `fream.nav.add({label, href})` | Einen Navigationseintrag hinzufügen. |

Verfügbare Bereiche sind `navbar.end` (in der Navigationsleiste zwischen Schnelles Anmelden und Abmelden, Knöpfe mit der Klasse `server-btn` sehen dort aus wie ihre Nachbarn), `footer.end`, `catalog.top`, `catalog.game.bottom`, `library.top`, `library.game.top`, `library.game.bottom`, `profile.top`, `profile.edit.media`, `settings.top`, `downloads.top`, `chat.top`.

`profile.edit.media` steht im Profil-Editor neben dem Upload-Knopf jedes Medien-Slots. Der Kontext beschreibt den Slot und lädt Dateien so hoch, als hätte der Nutzer sie ausgewählt, mit denselben Prüfungen und derselben Anzeige.

| Kontext | Inhalt |
|---|---|
| `slot` | `picture`, `frame`, `background` oder `card-background` |
| `formats()` | MIME-Typen, die der Server für den Slot annimmt |
| `maxSizeMb()` | Größte Datei in MB, `-1` ohne Grenze |
| `busy()` | Ein Upload der Seite läuft gerade |
| `use(file)` | Lädt die Datei in den Slot und liefert `{ok, error}` |

Alles, was über diese Stellen registriert wird, nimmt der Client beim Stoppen des Plugins zurück. Änderungen außerhalb der Andockstellen sind möglich, können aber bei Updates von Fream brechen.

### Weitere Aufrufe

| Aufruf | Zweck |
|---|---|
| `fream.api(path)` | Das eigene Backend. |
| `fream.http(url, options)` | Externe Adressen aus `network` der `plugin.json` über den Client-Kern, ohne CORS. Liefert `status`, `headers`, `body` als Text bei Textformaten und `bodyBase64` immer, auch für Bilder und Videos. |
| `fream.server.request(path)` | Jeder Endpunkt der Fream API mit dem Login des Nutzers. |
| `fream.invoke(command, args)` | Jeder Command des Client-Kerns. |
| `fream.settings`, `fream.toast`, `fream.navigate`, `fream.on('message')` | Wie im SDK. |
| `fream.file(name)` | URL einer Datei des Plugins. |

### Absturzschutz

Bringt `activate` den Client zum Absturz oder blockiert ihn länger als zehn Sekunden, überspringt der Client das Plugin beim nächsten Start. Die Einstellungen zeigen diesen Zustand und bieten einen erneuten Versuch an. Mit `--safe-mode` startet der Client ganz ohne ui und native Plugins.

## Stufe native

Ein natives Plugin liefert ein Programm pro Plattform mit.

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

Unterstützte Plattformen sind `linux-x86_64`, `linux-aarch64`, `windows-x86_64`, `windows-aarch64`, `macos-x86_64`, `macos-aarch64`. Ein Programm darf standardmäßig bis zu 40 MB groß sein, einstellbar mit `plugin_native_max_mb`.

### Protokoll

Das Programm liest einen JSON-Wert pro Zeile über stdin und schreibt einen JSON-Wert pro Zeile über stdout, bei höchstens 1 MB pro Zeile. Ausgaben auf stderr landen in `stderr.log` im Datenordner.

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

Gegenstück im Modul

```js
export async function activate(fream) {
    if (!fream.native.available) return;      // nur das Hauptfenster startet Programme
    fream.native.on((message) => console.log(message));
    fream.native.onExit(() => console.log('helper stopped'));
    await fream.native.start();
    await fream.native.send({ type: 'ping' });
}
```

### Regeln

- Das Programm startet nur, wenn das Plugin darum bittet, nie von selbst.
- Der Server schickt die SHA256 jedes Programms. Der Client startet nur genau diese Datei.
- Arbeitsverzeichnis ist der Datenordner des Plugins in `FREAM_PLUGIN_DATA`, die ID steht in `FREAM_PLUGIN_ID`.
- Das Programm endet, wenn das Plugin stoppt oder der Client beendet wird.
- Nutzer können native Programme immer ablehnen oder abschalten, auch bei Pflicht-Plugins.

<!-- page nav -->

---

[‹ Client-Teile](client-plugins.md) · [Inhalt](../README.md) · [Signieren und Verteilen ›](signing-distribution.md) · [English](../../en/plugins/ui-native.md)
