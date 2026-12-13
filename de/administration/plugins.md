# Plugins verwalten

Die Seite **Plugins** im Adminpanel (Recht `admin.plugins.manage`) listet alle Plugins mit Zustand, Version, Art, Stufe des Client-Teils und mitgebrachten Rechten. Die Entwicklung von Plugins beschreibt das Kapitel [Plugins](../plugins/overview.md).

![Vom Upload zum laufenden Plugin](../../diagrams/overview-plugin-lifecycle.svg)

## Plugin-Ordner

Alle Plugin-Dateien liegen in `plugins/` im Arbeitsverzeichnis des Servers.

| Pfad | Inhalt |
|---|---|
| `staging/` | Neue Jars mit ihren `.sig` Dateien, die der nächste Start übernimmt |
| `installed/<id>/` | Installierte Plugins |
| `trusted-keys/` | Öffentliche Schlüssel vertrauenswürdiger Herausgeber als `.pub` Dateien |
| `backups/` | Datenbanksicherungen vor Installationen und Updates |
| `state.json` | Entscheidungen des letzten Starts zu jeder Jar mit Begründung |

## Installation

**Aus einem Repository.** Über **Manage plugin repositories** wird die Adresse eines Katalogs hinzugefügt. Der Server liest ihn und zeigt seinen Namen und den Fingerabdruck seines Signierschlüssels. Den Fingerabdruck mit dem vergleichen, den die Autoren veröffentlichen, und bestätigen, siehe [Schlüssel von Repositorys](#schlüssel-von-repositorys). Die Repositorys erscheinen danach als aufklappbare Listen mit Name, Beschreibung, Art und Rechten jedes Plugins. **Install** lädt die Jar, prüft ihre SHA256 gegen den Katalog und legt sie samt Signatur und fehlender Abhängigkeiten in `staging/` ab. Um sie zu aktivieren, muss der Server neu gestartet werden.

**Per Upload.** Die Jar und gegebenenfalls die `.sig` Datei werden hochgeladen und landen in `staging/`. Um sie zu aktivieren, muss der Server ebenfalls neu gestartet werden.

## Prüfung beim Start

Beim Start prüft der Server für jede Jar in `staging/` und `installed/` die Signatur, das Manifest mit ID, Version und benötigten Versionen von Plugin-API, Server und Client, die Abhängigkeiten auf Vorhandensein, passende Versionen und Zyklen sowie die Regeln für den Code. Plugins, die alle Prüfungen bestehen, werden geladen und, falls eingeschaltet, gestartet. Abgelehnte Plugins bleiben mit Begründung sichtbar.

### Unsignierte Plugins

Plugins ohne vertrauenswürdige Signatur werden erst geladen, wenn ein Admin sie **für genau diese Jar** über **Load anyway** bestätigt und den Server neu startet. Jede Änderung an der Jar erfordert eine neue Bestätigung.

Das gilt auch für Client-Teile der Stufen `ui` und `native`, obwohl sie mit vollem Zugriff in jedem Client laufen, der sie installiert. Nur bestätigen, wenn klar ist, woher sie kommen.

Standardmäßig ist kein Schlüssel vertrauenswürdig. Schlüssel werden als `.pub` Datei in `trusted-keys/` abgelegt oder kommen von einem Repository, dessen Schlüssel der Admin bestätigt hat.

### Schlüssel von Repositorys

Ein Katalog kann den öffentlichen Schlüssel nennen, mit dem seine Plugins signiert sind. Dem Schlüssel wird beim ersten Kontakt vertraut.

1. Beim Hinzufügen eines Repositorys zeigt das Adminpanel den Fingerabdruck seines Schlüssels. Nach der Bestätigung durch den Admin ist der Schlüssel festgenagelt und liegt als `repository-<hash>.pub` in `trusted-keys/`.
2. Jedes Plugin und jedes Update aus diesem Repository muss dann mit diesem Schlüssel signiert sein, sonst wird der Download abgelehnt.
3. Nennt der Katalog später einen anderen Schlüssel oder keinen mehr, wird das Repository markiert. Bis der Admin den neuen Fingerabdruck verglichen und mit **Trust the new key** bestätigt hat, wird daraus nichts installiert oder aktualisiert. Dem alten Schlüssel wird danach nicht mehr vertraut, Plugins, die nur mit ihm signiert sind, brauchen ein Update aus dem Repository oder eine Bestätigung.

Auch ein Repository ohne Schlüssel lässt sich hinzufügen. Seine Plugins gelten dann als von einem unbekannten Schlüssel signiert und brauchen jeweils eine Bestätigung. Beim Entfernen eines Repositorys verschwindet auch sein Schlüssel, außer ein installiertes Plugin ist noch über ihn vertrauenswürdig.

## Verwaltung

| Aktion | Wirkung |
|---|---|
| Ein und aus | Startet oder stoppt das Plugin ohne Neustart. Endpunkte antworten nur, solange es läuft. |
| Zahnrad | Einstellungen des Plugins oder seine eigene Konfigurationsseite. Eigene Seiten eines Plugins mit Eintrag in der Navigation stehen dagegen direkt oben im Adminpanel. |
| Auto Update | Für Plugins aus einem Repository. Der Server prüft zwei Minuten nach dem Start und danach alle sechs Stunden auf neuere passende Versionen und legt sie bereit. Aktiv werden sie mit dem nächsten Neustart. |
| Daten löschen | Entfernt Datenbankschema, gespeicherte Einträge und Einstellungen des Plugins. Nur bei ausgeschaltetem Plugin möglich. |
| Deinstallieren | Entfernt das Plugin beim nächsten Start. Seine Daten bleiben erhalten, bis sie mit **Daten löschen** entfernt werden. |

Ein Repository lässt sich nur entfernen, wenn kein daraus installiertes Plugin-Auto-Update aktiviert hat.

## Rechte

Jedes Plugin besitzt das Recht `plugin.<id>.use`. Ohne dieses Recht erhält ein Nutzer den Client-Teil nicht und kann die Endpunkte des Plugins nicht aufrufen. Zusätzliche Rechte und Limits eines Plugins erscheinen auf der Seite **Roles**.

## Zustimmung der Nutzer

Client-Teile laufen auf den Geräten der Nutzer. Jede neue Version muss deshalb von jedem Nutzer einmal bestätigt werden. Der Dialog zeigt Stufe, Andockstellen, erlaubte Netzwerkziele und Rechte. Als Pflicht markierte Plugins lassen sich nicht ablehnen, ihre nativen Programme dagegen immer.

<!-- page nav -->

---

[‹ Multiplayer und Remote Play](multiplayer.md) · [Inhalt](../README.md) · [Die API nutzen ›](api.md) · [English](../../en/administration/plugins.md)
