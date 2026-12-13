# Das Adminpanel

Das Adminpanel ist unter der Grundadresse des Servers erreichbar, zum Beispiel `http://<server>:8080/`. Für den Zugang ist das Recht `admin.panel` nötig. Welche Seiten und Aktionen verfügbar sind, hängt von den weiteren Rechten des Nutzers ab.

## Navigation

Das seitliche Menü listet die Seiten in den Gruppen Games, Users, System und Plugin pages und zeigt nur die Seiten, für die der Admin das Recht hat.

## Seiten

| Seite | Funktion | Recht |
|---|---|---|
| **Games** | Spiele bearbeiten, identifizieren und ignorieren, Bilder, Tags, Executoren und Spielstand-Einträge pflegen | `admin.games.manage` |
| **Game Executors** | Executoren und Execution Plans verwalten | `admin.executors.manage` |
| **Runtimes** | Runtime-Quellen, Releases, Uploads und Löschen von Runtimes | `admin.runtimes.manage` |
| **Libraries** | Bibliotheken anlegen, scannen und Scanergebnisse prüfen | `admin.libraries.manage` |
| **Platforms** | [Plattformen](platforms.md) von Spielen anlegen, umbenennen und löschen | `admin.games.manage` |
| **Users** | Nutzer anlegen, bearbeiten, sperren und löschen, Rollen und persönliche Anpassungen vergeben | `admin.users.view`, `admin.users.manage`, `admin.roles.manage` |
| **Roles** | Rollen mit Rechten und Limits anlegen und sortieren | `admin.roles.manage` |
| **Plugins** | Plugins installieren, aktualisieren, schalten, konfigurieren und Repositorys verwalten | `admin.plugins.manage` |
| **Settings** | Server-Einstellungen, SSO-Provider und Neustart | `admin.settings.manage`, `admin.sso.manage`, `admin.system.restart` |

Plugins können eigene Seiten mit einem Eintrag in der Gruppe Plugin pages hinzufügen. Der Eintrag erscheint nur, solange das Plugin läuft und der Admin das Recht der Seite hat.

## Hintergrundaufgaben

Scans und Runtime-Downloads laufen im Hintergrund. Ihren Fortschritt zeigt das Adminpanel über den Event-Stream `GET /api/gm/tasks/status` an.

## Neustart

Änderungen an Plugins werden erst nach einem Neustart wirksam. Das Adminpanel startet den Server innerhalb des laufenden Prozesses neu, der Dienstmanager bemerkt davon nichts. Voraussetzung ist ein Start über die normale Main Class, wie es bei `java -jar` der Fall ist.

**Check and restart** im Plugin-Menü startet sofort neu, wenn nichts Aufmerksamkeit braucht. Ein Fenster **Warning** erscheint vorher nur, wenn ein Plugin keine vertrauenswürdige Signatur hat und nicht für genau diese Jar bestätigt ist, ein Plugin-Probleme meldet, eine Jar in `staging/` fehlerhaft ist oder der Server eine Warnung meldet. Bestätigte Plugins gelten als in Ordnung. Während des Neustarts wartet ein Fenster, bis der Server wieder antwortet, und lädt dann die Seite neu.

<!-- page nav -->

---

[‹ Updates und Backups](../installation/update-backup.md) · [Inhalt](../README.md) · [Bibliotheken und Spiele ›](libraries-games.md) · [English](../../en/administration/admin-panel.md)
