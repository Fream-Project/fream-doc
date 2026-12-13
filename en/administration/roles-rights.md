# Roles and rights

Access in Fream is controlled through roles. A role allows or denies rights and sets limits, and a user can have several roles. The server checks rights on every request. Clients additionally hide functions a user may not use.

![Origin of the effective rights of a user](../../diagrams/overview-permissions.svg)

## Rights and limits

A **right** allows an action, for example `chat.use`, and is allowed or not allowed by default. A **limit** is a numeric value per user, such as the maximum size of chat attachments in MB.

| Origin | Key | Description |
|---|---|---|
| Core | see table below | Rights and limits of Fream itself |
| Plugins | `plugin.<id>.use`, `plugin.<id>.<name>` | Every plugin automatically gets `plugin.<id>.use` and can define further rights and limits. |
| Content rights | `content.library.<id>`, `content.tag.<id>` | One right per library and per tag, allowed by default |

## Roles

| Field | Meaning |
|---|---|
| Name and description | Shown in the admin panel |
| Priority | Order of the roles, the higher one wins. Changed by moving roles up or down. |
| Follows defaults | Rights the role does not set itself apply according to their default. |
| Assign to new users | New accounts get this role. |
| Grants | Rights set to `ALLOW` or `DENY` |
| Limits | Values for limits |

There is always exactly one **admin role**. It has all rights, no limits and can be neither changed nor deleted. On the first start Fream also creates the role **USER**, which follows the defaults and is assigned to new users. It can be adjusted, renamed or deleted.

## Evaluation

Each right of a user is evaluated in this order.

1. The admin role allows everything.
2. A personal adjustment of the user decides, if present.
3. Otherwise the role with the **highest priority that sets the right** decides.
4. If no role sets the right, it is allowed when one of the roles of the user follows the defaults and the default is allowed.
5. In all other cases the right is denied.

Limits are determined the same way. The personal value applies, otherwise the value of the highest role that sets the limit, otherwise the default. A user without any role cannot log in.

### Example

Bob has the roles **Moderator** (priority 50) and **USER** (priority 10, follows defaults). Moderator allows `moderation.comments.delete` and denies `chat.gifs`.

| Right | Result | Reason |
|---|---|---|
| `moderation.comments.delete` | allowed | set by Moderator |
| `chat.gifs` | denied | set to `DENY` by Moderator, although the default would allow it |
| `chat.use` | allowed | set by no role, USER follows defaults, default allowed |
| `admin.panel` | denied | set by no role, default not allowed |

## Hiding games with content rights

To hide the games of a library or a tag from certain users, create a role that denies `content.library.<id>` or `content.tag.<id>` and assign it to these users with a higher priority than their other roles. The affected games then no longer appear in catalog, library, downloads or comments. Users with `admin.games.manage` still see all games.

## Protection against escalation

Users without the admin role are bound by fixed rules.

- They change only roles **below** their own highest role.
- They manage only users whose highest role is below their own, and never themselves.
- They grant only rights they have themselves, and limits at most up to their own value.
- They can neither grant nor revoke the admin role.

The last admin always keeps the admin role.

## Effect

Login tokens contain no rights. The server determines them on every request and caches them briefly. The cache is cleared on every change of roles, users, tags, libraries or plugins, so changes and locks take effect immediately, also for existing sessions.

## Core rights

| Right | Allows | Default |
|---|---|---|
| `account.login` | May log in at all. Without it the account is locked, including open sessions. | yes |
| `account.quickconnect.approve` | Log another device in with a code. | yes |
| `profile.edit` | Change name, description and other profile fields. | yes |
| `profile.media.picture` | Upload a profile picture. | yes |
| `profile.media.frame` | Upload a frame around the profile picture. | yes |
| `profile.media.background` | Upload a profile page background. | yes |
| `profile.media.card` | Upload a background of the user card. | yes |
| `devices.manage` | See and remove own devices, send them commands. | yes |
| `store.view` | See the games of the server. | yes |
| `game.acquire` | Add games to the own library. | yes |
| `game.download` | Download games from the server. | no |
| `runtime.download` | Download runtimes and emulators. | yes |
| `savegame.sync` | Upload, restore and delete own save games. | yes |
| `comment.read` | Read comments on games and profiles. | yes |
| `comment.write` | Write comments. | yes |
| `comment.media` | Attach pictures or videos to comments. | yes |
| `friends.use` | Send and answer friend requests, remove friends. | yes |
| `users.search` | Search other users. | yes |
| `profile.view.others` | Open the profiles of other users. | yes |
| `chat.use` | Chat with others. | yes |
| `chat.group.create` | Create group chats. | yes |
| `chat.attachments` | Send files in chats. | yes |
| `chat.gifs` | Search and send GIFs. | yes |
| `call.voice` | Talk in the voice chat of lobbies (enforced by the clients). | yes |
| `call.screenshare` | Share the screen in the voice chat (enforced by the clients). | yes |
| `multiplayer.create` | Create multiplayer lobbies. | yes |
| `multiplayer.join` | Join multiplayer lobbies. | yes |
| `multiplayer.invite` | Invite to lobbies and games. | yes |
| `remoteplay.own` | Stream between own devices. | yes |
| `remoteplay.host` | Let others play on this device (enforced by the clients). | yes |
| `remoteplay.join` | Play on the device of others (enforced by the clients). | yes |
| `moderation.comments.delete` | Delete comments of others. | no |
| `moderation.users.lock` | Lock and unlock accounts of users with lower roles. | no |
| `moderation.lobbies.delete` | Delete lobbies of others. | no |
| `admin.panel` | Open the admin panel. | no |
| `admin.games.manage` | Edit, identify, ignore games, change their media, tags and executors. | no |
| `admin.libraries.manage` | Add, scan and remove libraries. | no |
| `admin.executors.manage` | Edit executors and execution plans. | no |
| `admin.runtimes.manage` | Runtime sources, download, upload and remove runtimes. | no |
| `admin.users.view` | See the user list and user details. | no |
| `admin.users.manage` | Create, rename, delete users and set passwords. | no |
| `admin.roles.manage` | Roles, their rights, tags and the roles and rights of users. | no |
| `admin.settings.manage` | Change the server settings. | no |
| `admin.sso.manage` | SSO providers and their role mappings. | no |
| `admin.plugins.manage` | Install, switch and configure plugins and delete their data. | no |
| `admin.system.restart` | Restart the server. | no |
Rights marked "enforced by the clients" concern peer to peer functions whose traffic the server does not see. Here the clients check the rights of the other side, which the server delivers with the member list of a lobby.

## Core limits

| Limit | Meaning | Default |
|---|---|---|
| `savegame.history` | Older cloud saves per archive | 5 |
| `chat.attachment_mb` | Maximum file size in chats in MB | 25 |
| `comment.attachment_mb` | Maximum file size on comments in MB | 25 |
| `profile.media_mb` | Maximum size of profile picture, frame and backgrounds in MB | 25 |

<!-- page nav -->

---

[‹ Users and registration](users.md) · [Contents](../README.md) · [Single Sign On ›](sso.md) · [Deutsch](../../de/administration/roles-rights.md)
