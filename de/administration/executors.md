# Executoren

Ein Executor beschreibt, wie der Client ein Spiel ausführt. Mehrere Spiele können denselben Executor nutzen, Änderungen gelten dann für alle.

## Felder

| Feld | Bedeutung |
|---|---|
| Name | Wird Nutzern angezeigt, wenn ein Spiel mehrere Executoren hat |
| Execution Type | **Native Execution** startet das Spiel direkt, **Custom** nutzt eine oder mehrere Runtimes |
| Runs on | System des Clients, auf dem der Executor läuft (Linux, Windows, MacOS oder Custom). Der Client bietet nur Executoren für sein eigenes System an. |
| Suited for game platforms | Optionale [Plattformen](platforms.md), für die der Executor geeignet ist, etwa eine Konsole bei ihrem Emulator. Nur ein Hinweis |
| Linked Runtimes | Geordnete Liste von Runtimes, verfügbar als `{RUNTIME_PATH_0}`, `{RUNTIME_PATH_1}` und so weiter |
| Tag | Kurze Bezeichnung, die mit dem Executor angezeigt wird. Leer heißt automatisch. Mit Runtimes ist es die Kategorie der ersten Runtime, etwa Proton, ohne Runtimes Compatibility Layer. Bei nativer Ausführung ist es das System plus Native, etwa Linux Native. |
| Execution Plan | Schritte pro Phase, siehe [Execution Plans](execution-plans.md) |

## Executor anlegen

1. Unter **Game Executors** die Aktion **Add New Executor** wählen.
2. Name und Execution Type festlegen.
3. Bei Executoren mit Runtimes die Runtimes in der richtigen Reihenfolge wählen. Sie müssen vorher unter [Runtimes](runtimes.md) angelegt sein.
4. Den Execution Plan schreiben oder mit **Copy Execution Plan from Other Executor** übernehmen. Plans lassen sich als JSON exportieren und importieren.
5. Speichern und den Executor unter **Games** mit Spielen verknüpfen.

## Plans im Client

Der Client lädt Executoren und Plans vom Server und hält eine Kopie pro Gerät. Änderungen auf dem Server übernimmt er beim nächsten Aktualisieren. Unter **Einstellungen > Executor Manager** lässt sich ein Plan lokal anpassen. Die lokale Fassung gilt, bis der Plan erneut vom Server geladen wird.

## Runtimes im Client

Bei der Installation eines Spiels prüft der Client, welche Runtimes der Executor benötigt, und lädt fehlende zuerst. Jede Runtime liegt einmal pro Nutzer und Server vor und wird von allen Spielen gemeinsam genutzt. Nach dem Download laufen die Schritte von `ON_RUNTIME_INSTALL`, bspw. zum Entpacken.

> **Tipp**
>
> Ein Executor pro Werkzeug und Version erleichtert Umstellungen. Eine neue Version lässt sich so zunächst an einzelnen Spielen testen.

<!-- page nav -->

---

[‹ Plattformen](platforms.md) · [Inhalt](../README.md) · [Runtimes ›](runtimes.md) · [English](../../en/administration/executors.md)
