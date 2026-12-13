# Nutzer und Social

## user

| Klasse | Aufgabe |
|---|---|
| `User`, `UserEntity` | Konto mit Name, Passwort-Hash, Beschreibung, Profilmedien, Rollen-Zuweisungen, persönlichen Rechten und Limits, Freundschaftsanfragen und SSO-Kennzeichen |
| `UserService` | Suchen, anlegen, speichern. `UserServiceInternal` ergänzt Registrierung und die Formulare des Adminpanels. |
| `UserController` | Nutzerkarte, Zusammenfassung, Profilmedien und die Nutzerverwaltung des Adminpanels. |
| `OwningGame`, `OwningGameService` | Die Spiele in der Bibliothek eines Nutzers. |

![Package user](../../diagrams/backend-user.svg)

### user.profilemedia

Profilbild, Rahmen, Profilhintergrund und Kartenhintergrund. `ProfileMediaSlot` benennt jeden Slot mit seiner Medienkategorie und den erlaubten Formaten. `ProfileMediaFormat` erkennt eine Datei an ihrem Inhalt, nie an ihrem Namen oder dem Typ, den der Client schickt. Ein Upload wird unter einem sauberen Namen mit der echten Endung gespeichert. Die maximale Größe legt das Limit `profile.media_mb` fest.

![Package user.profilemedia](../../diagrams/backend-user-profilemedia.svg)

### user.sso

OpenID Connect. `SsoProviderEntity` enthält einen Provider mit seinen Rollen-Zuordnungen. `SsoAccountConverterService` führt die Discovery und den Token-Tausch aus, prüft den ID-Token gegen die Schlüssel des Providers, liest die Claims und findet oder erstellt das Fream-Konto. `SsoAccountLink` verknüpft Provider und Subject ID mit einem Fream-Nutzer. Siehe [Single Sign On](../administration/sso.md).

![Package user.sso](../../diagrams/backend-user-sso.svg)

## social

`ProfileController` liefert Profile, Nutzersuche, Freundschaftsanfragen und den Status "spielt gerade".

### social.friend

`FriendRelation` verbindet zwei Nutzer. Offene Anfragen liegen bei den Nutzern als eingehende und ausgehende Listen.

![Package social.friend](../../diagrams/backend-social-friend.svg)

### social.comment

Ein `Comment` gehört zu einem `CommentableObject`, also einem Spiel oder einem Nutzer. Ein Kommentar enthält Text und optional ein Medium. Der Besitzer eines Profils darf Kommentare darauf löschen.

![Package social.comment](../../diagrams/backend-social-comment.svg)

### social.messaging

Chats und die Zustellung von Nachrichten.

| Klasse | Aufgabe |
|---|---|
| `Chat`, `ChatService` | Ein Chat mit seinen Mitgliedern. Zwei Mitglieder ergeben einen Direktchat, mehr eine Gruppe. |
| `RawMessage` | Eine gespeicherte Nachricht. Ihr Inhalt ist ein `MessageInterface`, als JSON gespeichert. |
| `DataMessage` | Text und optional ein Medium, von einem Nutzer geschrieben. |
| `SystemMessage` | Hinweis des Servers, zum Beispiel eine Freundschaftsanfrage, ein Kommentar, ein Nutzer, der gegangen ist. `SystemMessageType` lässt sich durch Plugins erweitern. |
| `MessagingTracker` | Merkt sich, welcher Nutzer welche Nachricht noch nicht abgeholt hat. `GET /api/messaging/pull` leert das. Alte Einträge werden jede Minute aufgeräumt. |
| `StreamingResourceHttpRequestHandler` | Streamt Dateien mit Range-Unterstützung, für Medien. |

![Package social.messaging](../../diagrams/backend-social-messaging.svg)

### social.tracker

Online-Status, Geräte und laufende Spiele.

| Klasse | Aufgabe |
|---|---|
| `OnlineTracker` | Nutzer online und ihre Geräte aus den Heartbeats. Hält Befehle für Geräte bereit. Schickt Online und Offline-Hinweise. |
| `OnlineTrackingInterceptor` | Jede Anfrage zählt als Lebenszeichen. |
| `GamingTracker` | Wer gerade was spielt, für Freunde und die Nutzerkarte. |
| `DevicePresenceController` | Heartbeat, Gerätelisten und Gerätebefehle. |
| `UserDevice` | Ein Gerät, das der Nutzer je benutzt hat. Mit erstem und letztem Kontakt gespeichert. |

![Package social.tracker](../../diagrams/backend-social-tracker.svg)

<!-- page nav -->

---

[‹ Spieleverwaltung](game-management.md) · [Inhalt](../README.md) · [Features ›](features.md) · [English](../../en/backend/social-users.md)
