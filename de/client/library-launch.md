# Bibliothek, Download und Start

## Lokale Bibliothek

Der Client führt eine Bibliothek pro **Scope**, bestehend aus Speicherordner, Server und Nutzer. Ohne Speicherordner startet keine Installation. Die Spielseite zeigt dann einen Hinweis mit Link zu den Einstellungen.

| Ordner | Inhalt |
|---|---|
| `games/<Spiel ID>/` | Installiertes Spiel |
| `prefixes/<Spiel ID>/` | Prefix des Spiels, sofern der Plan einen verwendet |
| `tmp/<Spiel ID>/` | Chunks laufender Downloads und Importe |
| `compatibilitytools.d/` | Ein Ordner pro Runtime und Version |
| `metadata/` | Zusatzdaten, etwa der Avatar für `{USER_AVATAR}` |
| `logs/` | Logs der Spiele |

`ConfigStore` (Rust) speichert pro Spiel den gewählten Executor, die Startoptionen, den Installationsstand und den Stand jedes Spielstand-Archivs. Executoren und Plans liegen pro Bibliothek vor, als Kopie vom Server oder als lokale Anpassung.

Alle zehn Sekunden und beim Fokussieren des Fensters gleicht der Client die Ordner mit den Konfigurationen ab. Ein manuell angelegter Spielordner gilt als installiert, ein fehlender oder leerer als nicht installiert. Laufende Downloads, Importe und Deinstallationen bleiben davon unberührt.

## Download

![Download eines Spiels](../../diagrams/sequence-download.svg)

1. Der Client lädt das Manifest des Spiels.
2. Mehrere Worker laden die Chunks parallel und prüfen jeweils die SHA256-Prüfsumme.
3. Fehlgeschlagene Chunks werden nach 1, 5, 10, 30 und 60 Sekunden erneut angefordert. Als vorübergehend gelten Netzwerkfehler, Timeouts und die Statuscodes 5xx, 408 und 429. Fehler wie 404 oder ein voller Datenträger brechen sofort ab.
4. Nach dem letzten Chunk entpackt der Client das Spiel in den Spielordner.
5. Sind alle Runtimes vorhanden und für den Executor eingerichtet, laufen anschließend die Schritte von `ON_GAME_INSTALL`, andernfalls beim ersten Start. Schlägt ein Schritt fehl, entfernt der Client den neuen Prefix, der erste Start wiederholt die Schritte dann und zeigt den Fehler. Das Event `game-installed` informiert die Fenster.

Thread-Anzahl und Tempolimit wirken sofort. Zusätzliche Threads starten neue Worker, bei weniger Threads beenden sich überzählige Worker vor ihrem nächsten Chunk. Pausieren greift auch während einer laufenden Anfrage oder Wartezeit.

Ein **Import** liest die Chunks aus einem lokalen Ordner statt vom Server, mit denselben Prüfungen, und kann sie nach dem Entpacken löschen.

Vor dem ersten Start prüft der Client, welche Runtimes der Executor benötigt. Fehlende lädt er über `GET /api/media/{mediaId}` und führt anschließend `ON_RUNTIME_INSTALL` aus. Als fehlend gilt auch eine Runtime, die zwar geladen ist, deren Schritte in `ON_RUNTIME_INSTALL` für diesen Executor aber nie oder in einem älteren Stand liefen. In `library.json` steht dazu bei jeder Runtime unter `setups` die Executor-ID mit einem Hash ihrer Schritte.

## Start

![Start eines Spiels](../../diagrams/sequence-game-start.svg)

`launch_game` führt diese Schritte aus.

1. Konfiguration, Executor und Plan laden. Ein lokaler Plan hat Vorrang vor der Kopie vom Server.
2. Prüfen, ob das Spiel installiert, die Runtimes vollständig und für den Executor eingerichtet und die Startdatei vorhanden sind.
3. Bei Bedarf den Prefix anlegen und `ON_GAME_INSTALL` ausführen. Bei einem Fehler wird der unvollständige Prefix entfernt.
4. Cloud Saves abgleichen. Bei einem Konflikt bricht der Start ab, der Aufrufer fragt den Nutzer und startet mit dessen Entscheidung erneut.
5. Platzhalter und Umgebungsvariablen aufbauen und die Startoptionen des Nutzers einbeziehen.
6. Die Schritte von `ON_GAME_START` ausführen. Hintergrundbefehle werden gestartet und vermerkt, der letzte zutreffende Befehl startet das Spiel.
7. Mit aktivem Overlay läuft das Spiel in einer gamescope Sitzung auf dem Bildschirm des Hauptfensters, bei Remote Play in einem unsichtbaren gamescope mit der Auflösung des Zuschauers.
8. Den Spielstatus an den Server melden.

Solange ein Spiel läuft, hält der Client über `org.freedesktop.ScreenSaver` eine Sperre. Bildschirmschoner, Bildschirmsperre und automatischer Ruhezustand bleiben bis zum Ende des Spiels aus. Desktops ohne diesen Dienst, etwa eine gamescope Sitzung, bleiben unverändert.

Nach dem Ende des Spiels beendet der Client die Hintergrundbefehle mit SIGTERM und nach zwei Sekunden mit SIGKILL, führt `ON_GAME_CLOSE` aus, lädt geänderte Spielstände hoch und meldet das Ende an den Server. Probleme beim Upload erscheinen als Benachrichtigung.

Wird während des Spiels eine Lobby betreten oder verlassen, läuft `ON_MULTIPLAYER_LOBBY_CHANGE` mit den neuen Lobby-Werten.

## Fehler in Plans

Fehler in Plans erreichen das Frontend als `LaunchError::PlanFailed` mit Phase, Schrittnummer, Feld, Vorlage und Ursache. `lib/planError.ts` formuliert daraus eine Meldung in der Sprache des Nutzers. Im Terminal erscheinen dazu Zeilen mit `[ExecutionRunner ERROR]` und `[RunManager ERROR]`.

<!-- page nav -->

---

[‹ Kern (Rust)](rust-core.md) · [Inhalt](../README.md) · [Multiplayer, Sprachchats und Remote Play ›](multiplayer-streaming.md) · [English](../../en/client/library-launch.md)
