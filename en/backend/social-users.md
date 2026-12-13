# Users and social

## user

| Class | Task |
|---|---|
| `User`, `UserEntity` | Account with name, password hash, description, profile media, role assignments, personal grants and limits, friend requests and SSO flag |
| `UserService` | Search, create, save. `UserServiceInternal` adds registration and the admin forms. |
| `UserController` | User card, summary, profile media, and the user management of the admin panel. |
| `OwningGame`, `OwningGameService` | The games in the library of a user. |

![Package user](../../diagrams/backend-user.svg)

### user.profilemedia

Profile picture, frame, profile background and card background. `ProfileMediaSlot` names each slot with its media category and the accepted formats. `ProfileMediaFormat` recognises a file by its content, never by its name or the type the client sends. An upload is stored under a clean name with the real extension. The maximum size is set by the limit `profile.media_mb`.

![Package user.profilemedia](../../diagrams/backend-user-profilemedia.svg)

### user.sso

OpenID Connect. `SsoProviderEntity` holds a provider with its role mappings. `SsoAccountConverterService` runs the discovery, the token exchange, checks the ID token against the keys of the provider, reads the claims and finds or creates the Fream account. `SsoAccountLink` links provider and subject id with a Fream user. See [Single Sign On](../administration/sso.md).

![Package user.sso](../../diagrams/backend-user-sso.svg)

## social

`ProfileController` serves profiles, user search, friend requests and the "now playing" state.

### social.friend

`FriendRelation` connects two users. Open requests are stored at the users as incoming and outgoing lists.

![Package social.friend](../../diagrams/backend-social-friend.svg)

### social.comment

`Comment` belongs to a `CommentableObject`, which is a game or a user. A comment holds a message, which can be text or text with a medium. The owner of a profile may delete comments on it.

![Package social.comment](../../diagrams/backend-social-comment.svg)

### social.messaging

Chats and the delivery of messages.

| Class | Task |
|---|---|
| `Chat`, `ChatService` | A chat with its members. Two members make a direct chat, more make a group. |
| `RawMessage` | A stored message. Its content is a `MessageInterface`, stored as JSON. |
| `DataMessage` | Text and optional medium, written by a user. |
| `SystemMessage` | Notice of the server, for example a friend request, a comment, a user who left. `SystemMessageType` is extensible by plugins. |
| `MessagingTracker` | Remembers which user has not yet pulled which message. `GET /api/messaging/pull` empties it. Old entries are cleaned every minute. |
| `StreamingResourceHttpRequestHandler` | Streams files with range support, used for media. |

![Package social.messaging](../../diagrams/backend-social-messaging.svg)

### social.tracker

Online state, devices and games in progress.

| Class | Task |
|---|---|
| `OnlineTracker` | Online users and their devices from the heartbeats. Queues commands for devices. Sends online and offline notices. |
| `OnlineTrackingInterceptor` | Every request counts as a sign of life. |
| `GamingTracker` | Which user plays what, for friends and the user card. |
| `DevicePresenceController` | Heartbeat, device lists and device commands. |
| `UserDevice` | A device the user ever used. Stored with first and last seen time. |

![Package social.tracker](../../diagrams/backend-social-tracker.svg)

<!-- page nav -->

---

[‹ Game management](game-management.md) · [Contents](../README.md) · [Features ›](features.md) · [Deutsch](../../de/backend/social-users.md)
