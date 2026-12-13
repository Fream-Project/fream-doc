# Plugin-Host

Der Client lädt, prüft und führt die Clientteile von Plugins aus. Ihre Entwicklung beschreibt [Client-Teile](../plugins/client-plugins.md).

![Wie der Client Client-Teile ausführt](../../diagrams/overview-client-plugins.svg)

## Laden

1. Nach dem Login lädt `lib/plugins/clientPlugins.ts` über `GET /api/plugins` die Plugins, die der Nutzer verwenden darf, samt Client-Teil.
2. Für jeden neuen Versionkey fragt es nach Zustimmung (`PluginConsentDialog`), außer der Nutzer hat für diese Version schon geantwortet. Die Antwort liegt auf dem Server und gilt damit für jedes Gerät.
3. Es lädt das Zip einmal pro Version (`plugin_install`) nach `<App Daten>/plugins/<Server>/<id>/<Versionkey>/`. Ein Fortschritts-Toast zeigt größere Downloads.
4. Native Programme werden gegen die SHA256 geprüft, die der Server geschickt hat. Der Client startet nur genau diese Datei.

## Das Protokoll für Plugin-Dateien

Gecachte Dateien werden über das eigene Schema `fream-plugin://localhost/<Server>/<id>/<Versionkey>/<Datei>` ausgeliefert. Seiten von Plugins laufen also nicht mit dem Origin der App und können keine Tauri-Commands aufrufen. Jede Antwort trägt eine Content Security Policy, gebaut aus der `network` Liste des Plugins. Ein Plugin ohne Netzwerkziele erreicht nichts außerhalb seiner eigenen Dateien.

## Sandbox-Seiten

`PluginFrame` zeigt eine Seite eines Plugins in einem abgeschotteten iframe. `PluginSlot` und `PluginArea` setzen Frames an die Andockstellen (eigene Seite, Panel auf der Spielseite, Einstellungen, Overlay, Hintergrund). Die Seite kommuniziert mit dem Client ausschließlich über `postMessage` (`lib/plugins/bridge.ts`).

- `api` ruft die eigenen Endpunkte des Plugins mit dem Token des Nutzers auf. Der Token selbst erreicht die Seite nie.
- `http` läuft über den Proxy-Command `plugin_http`, der das Ziel gegen die `network` Liste prüft.
- Einstellungen pro Nutzer (auf dem Server) und pro Gerät (lokal), Toasts, Navigation, Rechteprüfungen, Nachrichten des Plugin-Backends.

Die SDK-Datei `fream-plugin-sdk.js` verpackt dieses Protokoll für Plugin-Autoren.

## Themes

Plugins ab Stufe theme dürfen eine CSS-Datei mitbringen. Der Client lädt sie in jedes Fenster und gibt Designwerte als CSS-Variablen weiter, zum Beispiel `--fream-bg` und `--fream-accent`.

## ui Module

`lib/plugins/uiPlugins.ts` importiert das Modul von Plugins der Stufe `ui` oder `native` in jedes Fenster und ruft `activate(fream)` auf. Alles, was ein Modul über die Andockstellen registriert, wird zurückgenommen, wenn das Plugin stoppt.

| Andockstelle | Zweck |
|---|---|
| `fream.areas.add(name, mount)` | Inhalt in einen benannten Bereich einfügen, zum Beispiel `library.top` oder `navbar.end`. |
| `fream.pages.replace(route, mount)` | Eine ganze Seite ersetzen, über ihre Route ID. |
| `fream.notifications.intercept(fn)` | Benachrichtigungen ändern oder verschlucken. |
| `fream.theme.set(vars)` | Designvariablen setzen. |
| `fream.nav.add(entry)` | Einen Navigationseintrag hinzufügen. |

**Absturzschutz.** Hat die Aktivierung eines Moduls den Client abstürzen lassen oder länger als zehn Sekunden blockiert, wird das Modul beim nächsten Start übersprungen. Die Einstellungen zeigen das, und der Nutzer kann es erneut versuchen. Eine neue Version wird von selbst wieder versucht. `--safe-mode` startet ganz ohne ui oder native Module.

## Benachrichtigungen von Plugins

Benachrichtigungen, die Server-Plugins mit `PluginNotifier` senden, zeigt das Hauptfenster wie eigene Benachrichtigungen. Sie kommen live als Systemnachricht `NOTIFICATION`. Zusätzlich holt der Client beim Start, jede Minute und wenn das Fenster den Fokus bekommt `GET /api/notifications`, so erscheinen auch die, die eintrafen, während der Client aus war. Jede wird einmal gezeigt und dann mit `DELETE /api/notifications/{id}` bestätigt. `pluginNotificationFormat.ts` wählt den Text der Sprache und lässt nur Links auf Seiten unter `/screens/` zu, `pluginNotifications.ts` holt und bestätigt.

## Native Programme

`plugins/native.rs` (`NativeHost`) startet das Programm eines Plugins erst, wenn das Plugin darum bittet und der Nutzer diese Version angenommen hat.

- Arbeitsordner ist der eigene Datenordner des Plugins (`FREAM_PLUGIN_DATA`). `FREAM_PLUGIN_ID` nennt das Plugin.
- Das Protokoll überträgt einen JSON-Wert pro Zeile über stdin und stdout, höchstens 1 MB pro Zeile. Antworten erreichen das Modul als Event `fream://plugin-native`.
- stderr landet in `stderr.log` im Datenordner.
- Das Programm endet, wenn das Plugin stoppt oder der Client beendet wird. Es läuft nur für das Hauptfenster.

<!-- page nav -->

---

[‹ Overlay im Spiel](overlay.md) · [Inhalt](../README.md) · [Moduldiagramme ›](diagrams.md) · [English](../../en/client/plugin-host.md)
