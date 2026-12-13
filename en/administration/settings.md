# Settings

Server settings are stored in the database and maintained in the admin panel under **Settings** (right `admin.settings.manage`). They are grouped by category, and every setting has a default value.

Keys, tokens and passwords are secret settings, namely `igdb_secret`, `steam_api_key`, `giphy_api_key`, `github_api_token` and those plugins declare as secret. The admin panel shows only whether a value is set. A new value replaces the old one, **Remove** clears it. Neither the API nor plugins get the value back. The same holds for the client secret of SSO providers.

## General

| Key | Default | Meaning |
|---|---|---|
| `registration_enabled` | `true` | Users may register with name and password. SSO has its own switch per provider. |
| `sandbox_user` | `fream-sandbox` | User for programs in the sandbox when the server runs as root, see [Requirements](../installation/requirements.md). |

## Library

| Key | Default | Meaning |
|---|---|---|
| `fream_data_root_path` | `/opt/fream/data` | Folder for all media such as covers, trailers, profile media, attachments, cloud saves, runtimes and plugin media |
| `needed_confidence_level` | `90` | Minimum match in percent when a scan looks up the metadata of a folder name. |

## API providers

| Key | Meaning |
|---|---|
| `main_game_api_provider` | Name of the metadata provider used by scans and searches. |
| Keys and tokens of providers | Every built in or plugin provider adds the settings it needs, for example an API key. Optional tokens raise rate limits. |

## Multiplayer

| Key | Default | Meaning |
|---|---|---|
| `multiplayer.lobby-subnet` | `10.0.0.0/24` | Address range for all lobbies. Every lobby gets a part of it. The range must not overlap with networks in use. |
| `multiplayer.p2p-ignored-subnets` | empty | Comma separated ranges that clients never offer as peer to peer address, for example a VPN that only some members have. |
| `multiplayer.stun-servers` | public servers | Comma separated `host[:port]` list. STUN determines the public address of a client. Without an entry, only local addresses and the relay are used. |
| `multiplayer.force-relay` | `false` | Send all traffic through the server. Only for tests. |

## Plugins

| Key | Default | Meaning |
|---|---|---|
| `plugin_upload_max_mb` | `100` | Largest plugin jar for uploads. |
| `plugin_media_max_mb` | `50` | Largest media file a plugin may store. |
| `plugin_client_max_mb` | `50` | Largest client part of a plugin, all files together. The client takes the limit from the server. |
| `plugin_native_max_mb` | `40` | Largest native program of a plugin. Applies from the next load of the plugin. |
| `plugin_catalog_max_mb` | `5` | Largest catalog of a plugin repository. |
| `plugin.<id>.enabled` | | Switch of a plugin. Changed on the plugin page, not here. |
| `plugin.<id>.<name>` | | Settings of plugins. Users with `admin.plugins.manage` may change them too. |

## Validation

Some settings are checked before they are saved, for example the subnets. A wrong value is refused with a message that says why. Plugins can add own checks for their settings.

## Limits per user

Values like the size of chat attachments or the number of kept saves are no settings. They are **limits** and are set per role. See [Roles and rights](roles-rights.md).

<!-- page nav -->

---

[‹ Single Sign On](sso.md) · [Contents](../README.md) · [Multiplayer and Remote Play ›](multiplayer.md) · [Deutsch](../../de/administration/settings.md)
