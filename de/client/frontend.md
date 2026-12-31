# Frontend (SvelteKit)

Das Frontend ist eine SvelteKit-3-App mit Svelte 5 im Single Page Modus (`adapter-static` mit `index.html` als Fallback). Tauri lädt es in eine Webview. In der Entwicklung liefert Vite es mit Hot Reload auf Port 1420 aus.

Die Konfiguration von SvelteKit steht in `vite.config.js` als Optionen von `sveltekit(...)`. Module aus `src/lib` werden über `#lib` mit Dateiendung importiert, zum Beispiel `#lib/api.ts` oder `#lib/components/Navbar.svelte`. Die Zuordnung steht im Feld `imports` der `package.json`. Den Zustand der aktuellen Seite liefert `page` aus `$app/state`. Komponenten mit `$:`-Anweisungen übernehmen Pfad oder Parameter nach jeder Navigation in eine eigene Variable, weil `$:` Änderungen an `page` nicht bemerkt.

## Routen

| Route | Seite |
|---|---|
| `/` | Startseite, leitet zu Login oder Bibliothek weiter |
| `/screens/authentication` | Serveradresse, Login, Registrierung, SSO, Schnelles Anmelden. |
| `/screens/catalog`, `/screens/catalog/game/[id]` | Katalog des Servers und Spieldetails. |
| `/screens/library`, `/screens/library/game/[id]` | Eigene Bibliothek und Spielseite mit Installation, Start, Executor, Startoptionen, Spielständen und Remote Play |
| `/screens/downloads` | Download-Manager. |
| `/screens/chat` | Chats. Auch in einem eigenen Fenster. |
| `/screens/multiplayer` | Lobbys. Auch in einem eigenen Fenster. |
| `/screens/game-invite` | Lobby-Mitglieder für eine Spieleinladung wählen. |
| `/screens/notification` | Benachrichtigungen. |
| `/screens/profile/me`, `/screens/profile/[id]`, `/screens/profile/edit` | Profile. |
| `/screens/settings`, `.../executors`, `.../runtime` | Einstellungen, lokaler Executor und Runtime-Manager. |
| `/screens/plugin/[id]` | Eigene Seite eines Plugins. |
| `/overlay` | Die Seite des Overlay-Prozesses. |

Ist der Server nicht erreichbar, zeigen Katalog, Bibliothek, Spielseiten und Profile einen Verbindungsfehler mit der Schaltfläche **Erneut versuchen** statt einer endlosen Ladeanzeige. Scheitert der Wechsel zu einem anderen Profil, verschwindet das bisher gezeigte Profil, damit es nicht unter der neuen Adresse stehen bleibt.

Beim Start prüft das Wurzellayout die gespeicherte Anmeldung mit `GET /api/auth/validate`. Fehlt das Token, ist es abgelaufen oder lehnt der Server es mit 401 oder 403 ab, löscht der Client es und öffnet die Anmeldeseite. Ist der Server nicht erreichbar oder antwortet mit einem anderen Fehler, bleibt die Anmeldung erhalten, und die Seiten zeigen den Verbindungsfehler, bis ein neuer Versuch gelingt. Die Startseite `/` leitet mit Token zum Katalog weiter, ohne Token zur Anmeldung.

Das Wurzellayout (`routes/+layout.svelte`) enthält die gemeinsamen Elemente aller Seiten wie Titelleiste, Toasts, Nutzerkarten, Dialog für Spielstand-Konflikte, Plugin-Host, Zustimmungsdialoge und Controller-Navigation.

## Bibliothekscode

| Ordner oder Datei | Inhalt |
|---|---|
| `lib/api.ts` | Serveradresse und Token, Login und die häufigsten API-Aufrufe. |
| `lib/api/` | API-Aufrufe für Geräte, Nachrichten und Multiplayer. |
| `lib/tauri/` | Typisierte Hüllen um die Commands des Kerns, zum Beispiel `library.ts`. `scope.ts` bildet den Scope einer Bibliothek aus Speicherordner, Server und Nutzer, den jeder Bibliotheks-Command erwartet. |
| `lib/stores/` | Svelte Stores für Bibliothek, Downloads, Filter, Seitenaufteilung und `permissionStore` |
| `lib/components/` | Gemeinsame Komponenten wie Navigation, Chat, Kommentare, Spielstand-Manager, Dialoge und Nutzerkarten, mit Unterordnern für Overlay, Stream und Plugins |
| `lib/stream/` | Client des Stream-Zuschauers, Codec und Eingabe-Vorlieben, Pad-Belegung. |
| `lib/plugins/` | Hosting der Client-Teile von Plugins, siehe [Plugin-Host](plugin-host.md). |
| `lib/dialogs.ts` | Zentrale Abfragen und Hinweise, per Controller bedienbar. |
| `lib/i18n/` | `de.json` und `en.json`. |

## Rechte in der Oberfläche

`permissionStore` lädt nach dem Login und bei Änderungen `GET /api/user/permissions`. Komponenten fragen `$can('game.download')` und blenden aus, was der Nutzer nicht darf. Der Server prüft jede Anfrage trotzdem. Startet ein Download nicht oder bricht er mit einem Fehler ab, steht der Grund unter den Knöpfen des Spiels (eine Ablehnung des Servers mit 403 als fehlendes Recht).

## Texte

Jeder sichtbare Text, auch Tooltips, Titel und Bezeichnungen für Screenreader, kommt über svelte i18n aus `lib/i18n/de.json` und `en.json`.

## Controller-Navigation

Der Kern liest Controller nativ und schickt `fream://pad-nav` Events an das Fenster im Fokus. `lib/padNav.ts` bewegt daraufhin einen Fokus über die Seite.

- Steuerkreuz und linker Stick gehen zum nächsten Bedienelement in dieser Richtung.
- A aktiviert, B geht zurück oder schließt einen Dialog, Y schließt das Chat- oder Multiplayer-Fenster.

## Diagnose

`lib/uiDiagnostics.ts` merkt, wenn die Oberfläche länger als 250 ms blockiert, und schreibt über den Command `ui_log` eine Zeile in das Terminal-Log des Clients.

<!-- page nav -->

---

[‹ Aufbau](overview.md) · [Inhalt](../README.md) · [Kern (Rust) ›](rust-core.md) · [English](../../en/client/frontend.md)
