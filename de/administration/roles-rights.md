# Rollen und Rechte

Zugriffe werden in Fream über Rollen gesteuert. Eine Rolle erlaubt oder verbietet Rechte und setzt Limits, ein Nutzer kann mehrere Rollen haben. Der Server prüft die Rechte bei jeder Anfrage. Die Clients blenden zusätzlich Funktionen aus, die ein Nutzer nicht verwenden darf.

![Herkunft der wirksamen Rechte eines Nutzers](../../diagrams/overview-permissions.svg)

## Rechte und Limits

Ein **Recht** erlaubt eine Aktion, zum Beispiel `chat.use`, und ist standardmäßig erlaubt oder nicht erlaubt. Ein **Limit** ist ein Zahlenwert pro Nutzer, etwa die maximale Größe von Chat-Anhängen in MB.

| Herkunft | Schlüssel | Beschreibung |
|---|---|---|
| Kern | siehe Tabelle unten | Rechte und Limits von Fream selbst |
| Plugins | `plugin.<id>.use`, `plugin.<id>.<name>` | Jedes Plugin erhält automatisch `plugin.<id>.use` und kann weitere Rechte und Limits definieren. |
| Inhaltsrechte | `content.library.<id>`, `content.tag.<id>` | Ein Recht pro Bibliothek und pro Tag, standardmäßig erlaubt |

## Rollen

| Feld | Bedeutung |
|---|---|
| Name und Beschreibung | Anzeige im Adminpanel |
| Priorität | Reihenfolge der Rollen, die höhere gewinnt. Wird durch Verschieben der Rollen geändert. |
| Follows Defaults | Rechte, die die Rolle nicht selbst setzt, gelten entsprechend ihrem Standard. |
| Assign to new users | Neue Konten erhalten diese Rolle. |
| Grants | Rechte mit `ALLOW` oder `DENY` |
| Limits | Werte für Limits |

Es gibt immer genau eine **Admin-Rolle**. Sie hat alle Rechte, keine Limits und lässt sich weder ändern noch löschen. Beim ersten Start legt Fream zusätzlich die Rolle **USER** an, die den Standards folgt und neuen Nutzern zugewiesen wird. Sie kann angepasst, umbenannt oder gelöscht werden.

## Auswertung

Für jedes Recht eines Nutzers gilt diese Reihenfolge.

1. Die Admin-Rolle erlaubt alles.
2. Eine persönliche Anpassung des Nutzers entscheidet, sofern vorhanden.
3. Andernfalls entscheidet die Rolle mit der **höchsten Priorität, die das Recht setzt**.
4. Setzt keine Rolle das Recht, gilt es als erlaubt, wenn eine Rolle des Nutzers den Standards folgt und der Standard erlaubt ist.
5. In allen anderen Fällen ist das Recht verboten.

Limits werden genauso ermittelt. Es gilt der persönliche Wert, sonst der Wert der höchsten Rolle, die das Limit setzt, sonst der Standard. Ein Nutzer ohne Rolle kann sich nicht anmelden.

### Beispiel

Bob hat die Rollen **Moderator** (Priorität 50) und **USER** (Priorität 10, folgt den Standards). Moderator erlaubt `moderation.comments.delete` und verbietet `chat.gifs`.

| Recht | Ergebnis | Grund |
|---|---|---|
| `moderation.comments.delete` | erlaubt | von Moderator gesetzt |
| `chat.gifs` | verboten | von Moderator mit `DENY` gesetzt, obwohl der Standard erlaubt wäre |
| `chat.use` | erlaubt | von keiner Rolle gesetzt, USER folgt den Standards, Standard erlaubt |
| `admin.panel` | verboten | von keiner Rolle gesetzt, Standard nicht erlaubt |

## Spiele über Inhaltsrechte ausblenden

Um die Spiele einer Bibliothek oder eines Tags für bestimmte Nutzer auszublenden, wird eine Rolle angelegt, die `content.library.<id>` oder `content.tag.<id>` verbietet, und diesen Nutzern mit höherer Priorität als ihre übrigen Rollen zugewiesen. Betroffene Spiele erscheinen dann weder im Katalog noch in der Bibliothek, bei Downloads oder in Kommentaren. Nutzer mit `admin.games.manage` sehen weiterhin alle Spiele.

## Schutz vor Rechteausweitung

Für Nutzer ohne Admin-Rolle gelten feste Regeln.

- Sie ändern nur Rollen **unterhalb** ihrer eigenen höchsten Rolle.
- Sie verwalten nur Nutzer, deren höchste Rolle unter ihrer eigenen liegt, und nie sich selbst.
- Sie vergeben nur Rechte, die sie selbst besitzen, und Limits höchstens bis zum eigenen Wert.
- Sie können die Admin-Rolle weder vergeben noch entziehen.

Der letzte Admin behält die Admin-Rolle in jedem Fall.

## Wirksamkeit

Login-Tokens enthalten keine Rechte. Der Server ermittelt sie bei jeder Anfrage und hält sie kurz im Cache, der bei jeder Änderung an Rollen, Nutzern, Tags, Bibliotheken oder Plugins geleert wird. Änderungen und Sperren wirken dadurch sofort, auch für bestehende Sitzungen.

## Rechte des Kerns

| Recht | Erlaubt | Standard |
|---|---|---|
| `account.login` | Darf sich überhaupt anmelden. Ohne dieses Recht ist das Konto gesperrt, auch offene Sitzungen. | ja |
| `account.quickconnect.approve` | Ein anderes Gerät mit einem Code anmelden. | ja |
| `profile.edit` | Name, Beschreibung und andere Profilfelder ändern. | ja |
| `profile.media.picture` | Ein Profilbild hochladen. | ja |
| `profile.media.frame` | Einen Rahmen um das Profilbild hochladen. | ja |
| `profile.media.background` | Einen Hintergrund für die Profilseite hochladen. | ja |
| `profile.media.card` | Einen Hintergrund für die Nutzerkarte hochladen. | ja |
| `devices.manage` | Eigene Geräte sehen und entfernen, ihnen Befehle schicken. | ja |
| `store.view` | Die Spiele des Servers sehen (Katalog). | ja |
| `game.acquire` | Spiele zur eigenen Bibliothek hinzufügen. | ja |
| `game.download` | Spiele vom Server laden. | nein |
| `runtime.download` | Runtimes und Emulatoren laden. | ja |
| `savegame.sync` | Eigene Spielstände hochladen, wiederherstellen und löschen. | ja |
| `comment.read` | Kommentare zu Spielen und Profilen lesen. | ja |
| `comment.write` | Kommentare schreiben. | ja |
| `comment.media` | Bilder oder Videos an Kommentare hängen. | ja |
| `friends.use` | Freundschaftsanfragen senden und beantworten, Freunde entfernen. | ja |
| `users.search` | Andere Nutzer suchen. | ja |
| `profile.view.others` | Die Profile anderer Nutzer öffnen. | ja |
| `chat.use` | Mit anderen chatten. | ja |
| `chat.group.create` | Gruppenchats erstellen. | ja |
| `chat.attachments` | Dateien in Chats senden. | ja |
| `chat.gifs` | GIFs suchen und senden. | ja |
| `call.voice` | Im Sprachchat von Lobbys sprechen (prüfen die Clients). | ja |
| `call.screenshare` | Im Sprachchat den Bildschirm teilen (prüfen die Clients). | ja |
| `multiplayer.create` | Multiplayer-Lobbys erstellen. | ja |
| `multiplayer.join` | Multiplayer-Lobbys beitreten. | ja |
| `multiplayer.invite` | In Lobbys und Spiele einladen. | ja |
| `remoteplay.own` | Zwischen eigenen Geräten streamen. | ja |
| `remoteplay.host` | Andere auf diesem Gerät spielen lassen (prüfen die Clients). | ja |
| `remoteplay.join` | Auf dem Gerät anderer spielen (prüfen die Clients). | ja |
| `moderation.comments.delete` | Kommentare anderer löschen. | nein |
| `moderation.users.lock` | Konten von Nutzern mit niedrigeren Rollen sperren und entsperren. | nein |
| `moderation.lobbies.delete` | Lobbys anderer löschen. | nein |
| `admin.panel` | Das Adminpanel öffnen. | nein |
| `admin.games.manage` | Spiele bearbeiten, identifizieren, ignorieren, ihre Medien, Tags und Executoren ändern. | nein |
| `admin.libraries.manage` | Bibliotheken anlegen, scannen und entfernen. | nein |
| `admin.executors.manage` | Executoren und Execution Plans bearbeiten. | nein |
| `admin.runtimes.manage` | Runtime-Quellen, Download, Upload und Löschen von Runtimes. | nein |
| `admin.users.view` | Die Nutzerliste und Nutzerdetails sehen. | nein |
| `admin.users.manage` | Nutzer anlegen, umbenennen, löschen und Passwörter setzen. | nein |
| `admin.roles.manage` | Rollen, ihre Rechte, Tags und die Rollen und Rechte von Nutzern. | nein |
| `admin.settings.manage` | Die Server-Einstellungen ändern. | nein |
| `admin.sso.manage` | SSO-Provider und ihre Rollen-Zuordnungen. | nein |
| `admin.plugins.manage` | Plugins installieren, schalten, konfigurieren und ihre Daten löschen. | nein |
| `admin.system.restart` | Den Server neu starten. | nein |
Mit "prüfen die Clients" gekennzeichnete Rechte betreffen Peer-to-Peer Funktionen, deren Verkehr der Server nicht sieht. Die Clients prüfen hier die Rechte der Gegenseite, die der Server mit der Mitgliederliste einer Lobby ausliefert.

## Limits des Kerns

| Limit | Bedeutung | Standard |
|---|---|---|
| `savegame.history` | Ältere Cloud Saves pro Archiv | 5 |
| `chat.attachment_mb` | Maximale Dateigröße in Chats in MB | 25 |
| `comment.attachment_mb` | Maximale Dateigröße an Kommentaren in MB | 25 |
| `profile.media_mb` | Maximale Größe von Profilbild, Rahmen und Hintergründen in MB | 25 |

<!-- page nav -->

---

[‹ Nutzer und Registrierung](users.md) · [Inhalt](../README.md) · [Single Sign On ›](sso.md) · [English](../../en/administration/roles-rights.md)
