# Runtimes

Runtimes sind Dateien, die Spiele zusätzlich zu ihren eigenen Dateien benötigen, etwa ein Compatibility Layer, ein Emulator, eine Firmware oder Schlüssel. Der Server speichert sie als Medien, die Clients laden sie bei Bedarf herunter.

## Runtime aus einer Quelle

Eine **Runtime-Quelle** ist die Releaseseite eines Code-Repositorys. Der Server listet deren Releases und lädt das gewählte herunter.

1. Unter **Runtimes** eine Quelle mit Name, Provider, Repository-Kennung (etwa `owner/project`) und Kategorie anlegen.
2. Die Quelle öffnen, um die neuesten Releases anzuzeigen.
3. Ein Release wählen. Der Download läuft im Hintergrund mit Fortschrittsanzeige.

Die Kombination aus Name, Kategorie und Version ist eindeutig.

## Runtime hochladen

Dateien ohne Releaseseite werden mit Name, Version und Kategorie hochgeladen. Der Server speichert den Inhalt unverändert unter einer eigenen ID, die Endung bleibt erhalten. Was im Client mit der Datei geschieht, legen die Schritte in `ON_RUNTIME_INSTALL` des Executors fest.

## Installation im Client

Der Client lädt jede Runtime einmal pro Nutzer und Server und führt anschließend `ON_RUNTIME_INSTALL` aus. Die geladene Datei steht unter einem eigenen Namen mit der ursprünglichen Endung als `{DOWNLOADED_ENTITY_n}` bereit, der Zielordner als `{RUNTIME_PATH_n}`, wobei `n` die Position der Runtime im Executor ist.

Nutzen mehrere Executors dieselbe Runtime, führt der Client die Schritte jedes Executors für sie aus. Er merkt sich zu jeder Runtime, für welche Executors und welchen Stand ihrer Schritte sie eingerichtet ist. Kommt ein Executor später hinzu oder ändern sich seine Schritte in `ON_RUNTIME_INSTALL`, gilt die Runtime für ihn als nicht eingerichtet und wird erneut geladen. Unter Einstellungen bei den Executors steht sie dann als „Für diesen Executor nicht eingerichtet“. Schlägt die Einrichtung fehl, entfernt der Client den Runtime-Ordner wieder, sodass sie nicht als installiert gilt.

| Datei | Typischer Schritt |
|---|---|
| `.tar`, `.tar.gz`, `.tar.xz`, `.zip` | `UNPACK_ARCHIVE` mit `{DOWNLOADED_ENTITY_0}`. Ziel ist der Runtime-Ordner, sofern kein Arbeitsverzeichnis angegeben ist. Die Art des Archivs erkennt der Client am Inhalt, nicht an der Endung. |
| Andere Dateien | `EXECUTE_COMMAND`, zum Beispiel `cp "{DOWNLOADED_ENTITY_1}" "{RUNTIME_PATH_1}/firmware.bin"` |
| Dateien ohne Endung | Werden wie andere Dateien kopiert |

Beim Entpacken eines Zip-Archivs bricht der Client ab, wenn ein Eintrag aus dem Zielordner herausführt oder ein Link auf eine Stelle außerhalb zeigt. SUID-, SGID- und Sticky-Bits übernimmt er nicht.

## Löschen

Runtimes, die noch ein Executor verwendet, lassen sich nicht löschen. Nutzer entfernen Runtimes von ihrem Gerät im Client unter **Einstellungen > Runtime Manager**.

<!-- page nav -->

---

[‹ Executoren](executors.md) · [Inhalt](../README.md) · [Execution Plans ›](execution-plans.md) · [English](../../en/administration/runtimes.md)
