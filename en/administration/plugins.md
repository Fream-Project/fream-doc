# Managing plugins

The page **Plugins** in the admin panel (right `admin.plugins.manage`) lists all plugins with state, version, kind, level of the client part and the rights they bring. Plugin development is described in the chapter [Plugins](../plugins/overview.md).

![From upload to a running plugin](../../diagrams/overview-plugin-lifecycle.svg)

## Plugin folder

All plugin files are stored in `plugins/` in the working directory of the server.

| Path | Content |
|---|---|
| `staging/` | New jars with their `.sig` files, taken over by the next start |
| `installed/<id>/` | Installed plugins |
| `trusted-keys/` | Public keys of trusted publishers as `.pub` files |
| `backups/` | Database backups made before installations and updates |
| `state.json` | Decisions of the last start for every jar, with reasons |

## Installation

**From a repository.** Add the address of a catalog through **Manage plugin repositories**. The server reads it and shows its name and the fingerprint of its signing key. Compare the fingerprint with the one the authors publish and confirm it, see [Keys of repositories](#keys-of-repositories). The repositories then appear as collapsible lists with name, description, kind and rights of each plugin. **Install** downloads the jar, checks its SHA256 against the catalog and places it together with its signature and missing dependencies in `staging/`. To activate it, the server has to be restarted.

**By upload.** The jar and, if available, its `.sig` file are uploaded to `staging/`. To activate it, the server has to be restarted as well.

## Checks at startup

At startup the server checks for every jar in `staging/` and `installed/` the signature, the manifest with ID, version and required versions of plugin API, server and client, the dependencies for presence, matching versions and cycles, and the code rules. Plugins that pass all checks are loaded and, if switched on, started. Rejected plugins remain visible with the reason.

### Unsigned plugins

Plugins without a trusted signature are only loaded after an admin confirms them **for exactly this jar** with **Load anyway** and restarts the server. Every change to the jar requires a new confirmation.

This applies to client parts of the levels `ui` and `native` too, although they run with full access inside every client that installs them. Confirm them only when their origin is known.

No key is trusted by default. Keys are placed as `.pub` file in `trusted-keys/`, or come from a repository whose key the admin confirmed.

### Keys of repositories

A catalog can name the public key its plugins are signed with. The key is trusted on the first contact.

1. When a repository is added, the admin panel shows the fingerprint of its key. After the admin confirms it, the key is pinned and written to `trusted-keys/` as `repository-<hash>.pub`.
2. Every plugin and every update from this repository must then be signed by this key, otherwise the download is refused.
3. When the catalog names another key later, or no key any more, the repository is marked. Nothing is installed or updated from it until the admin compares the new fingerprint and confirms it with **Trust the new key**. The old key is then no longer trusted, plugins signed only by it need an update from the repository or a confirmation.

A repository without a key can be added too. Its plugins then count as signed by an unknown key and need a confirmation each. Removing a repository also removes its key, unless an installed plugin is still trusted through it.

## Management

| Action | Effect |
|---|---|
| On and off | Starts or stops the plugin without a restart. Endpoints only answer while it runs. |
| Gear icon | Settings of the plugin or its own configuration page. Own pages of a plugin with an entry in the navigation are directly at the top of the admin panel instead. |
| Auto update | For plugins from a repository. The server checks two minutes after startup and then every six hours for newer compatible versions and stages them. They become active with the next restart. |
| Delete data | Removes database schema, stored entries and settings of the plugin. Only possible while the plugin is switched off. |
| Uninstall | Removes the plugin at the next start. Its data is kept until it is removed with **Delete data**. |

A repository can only be removed when no plugin installed from it has auto update enabled.

## Rights

Every plugin has the right `plugin.<id>.use`. Without it a user does not receive the client part and cannot call the endpoints of the plugin. Additional rights and limits of a plugin appear on the page **Roles**.

## User consent

Client parts run on the devices of the users. Every new version therefore has to be confirmed once by every user. The dialog shows level, docking places, allowed network targets and rights. Plugins marked as required cannot be declined, but their native programs always can.

<!-- page nav -->

---

[‹ Multiplayer and Remote Play](multiplayer.md) · [Contents](../README.md) · [Using the API ›](api.md) · [Deutsch](../../de/administration/plugins.md)
