# Begriffe

| Begriff | Bedeutung |
|---|---|
| Adminpanel | Weboberfläche des Servers für Administratoren. |
| Archiv (Spielstand) | Alle Versionen eines gesicherten Spielstand-Eintrags auf dem Server. |
| Bibliothek (Server) | Ordner auf dem Server mit einem Unterordner pro Spiel. |
| Bibliothek (Nutzer) | Die Spiele, die ein Nutzer hinzugefügt hat. Nur diese lassen sich herunterladen. |
| Chunk | Teil eines gepackten Spiels. Der Client lädt und prüft jeden Chunk einzeln. |
| Client-Teil | Teil eines Plugins, der im Fream Client läuft. |
| Execution Plan | Liste von Schritten pro Phase für Installation, Start und Beenden eines Spiels. |
| Executor | Legt fest, wie ein Spiel startet. Besteht aus Operator, Runtimes und Execution Plan. |
| Game Bridge | Lokale Verbindung zwischen einem laufenden Spiel und dem Fream Client, etwa für Einladungen. |
| Inhaltsrecht | Recht pro Bibliothek (`content.library.<id>`) oder pro Tag (`content.tag.<id>`). |
| Katalog | Alle Spiele, die ein Nutzer auf dem Server sehen darf. |
| Limit | Zahlenwert pro Nutzer, den Rollen setzen, z. B. die maximale Größe von Chat-Anhängen. |
| Lobby | Virtuelles Netzwerk von Spielern, in dem jedes Mitglied eine Adresse erhält. |
| Manifest | Datei `manifest.sha256` eines Spiels mit Prüfsumme und Name jedes Chunks. |
| Operator | Teil eines Executors, nativ oder mit Runtimes. |
| Overlay | Fream-Fenster über einem laufenden Spiel. |
| Phase | Zeitpunkt, zu dem ein Schritt eines Execution Plans ausgeführt wird. |
| Platzhalter | Name in geschweiften Klammern wie `{GAME_DIR}`, den der Client vor einem Schritt ersetzt. |
| Prefix | Ordner pro Spiel für Daten eines Compatibility Layers oder Emulators (`{PREFIX_PATH}`). |
| Recht | Berechtigung für eine Aktion, zum Beispiel `chat.use`. |
| Relay | Weiterleitung von Paketen über den Server, wenn keine direkte Verbindung möglich ist. |
| Remote Play | Streaming und Spielen eines Spiels auf einem anderen Gerät. |
| Rolle | Benannte Sammlung von Rechten und Limits mit einer Priorität. |
| Runtime | Werkzeug oder Datei, die ein Spiel benötigt, etwa ein Compatibility Layer, ein Emulator oder eine Firmware. |
| Speicherordner | Ordner, in dem der Client alle Daten ablegt, getrennt nach Server und Nutzer. |
| Spielstand-Eintrag | Ort auf dem Gerät, dessen Inhalt mit der Cloud abgeglichen wird. |
| Staging | Plugin-Ordner für neue Jars, die beim nächsten Start übernommen werden. |
| Versionkey | Prüfsumme einer Plugin-Version. Zustimmungen der Nutzer gelten pro Versionkey. |

<!-- page nav -->

---

[‹ Wie Fream funktioniert](how-it-works.md) · [Inhalt](../README.md) · [Quick Start ›](../quick-start.md) · [English](../../en/introduction/glossary.md)
