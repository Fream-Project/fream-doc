# What plugins can do

Plugins extend Fream without changing the core. A plugin is a jar file that the server loads at startup, and it can contain code for the server, a part for the client, or both.

![Kinds of plugins and levels of client parts](../../diagrams/overview-plugin-kinds.svg)

## Kinds

| Kind | Content | Typical use |
|---|---|---|
| **Server plugin** | Java code running in the server | Endpoints, metadata, GIF or runtime providers, reactions to events, own settings, rights and tables |
| **Server and client** | Java code and the folder `fream-client/` | Features with their own backend and their own pages in the client |
| **Client plugin** | Only `fream-client/` and `type=client` in the manifest, without Java code | Themes, small tool pages, adjustments of the interface |

## Levels of a client part

Each level includes the capabilities of the previous ones. Every level is loaded when the jar is signed by a trusted key or the admin confirms it, the admin decides.

| Level | Capabilities |
|---|---|
| `sandbox` | Own pages in isolated frames, as a page in the navigation, panel on game pages, section in the settings, window in the overlay or invisible background page |
| `theme` | Additionally a CSS file for the whole client |
| `ui` | Additionally a JavaScript module with full access inside the client that adds or replaces parts of the interface through docking points |
| `native` | Additionally an own program per platform that the module talks to through JSON lines |

Users confirm every new version of a client part and can decline plugins that are not marked as required. Native programs can always be declined.

## Capabilities on the server

- all **service interfaces** of the plugin API that the core uses as well, for example for games, users, media, settings, chats and saves
- **events** of the core through `FreamEventListener`
- **settings** through `SettingsContributor` and `SettingValidator`
- **rights and limits** through the descriptor or a `PermissionContributor`
- **providers** based on `AbstractGameApiProvider`, `AbstractGifApiProvider` or `AbstractRuntimeApiProvider`
- **data** in a key value store or in own JPA entities with Flyway migrations in an own schema
- **messages** to the clients of a user through `PluginMessenger`
- an own **admin page** behind the gear icon in the plugin menu

## Rules

- Code lives in the package `org.fream.plugins.<id>`. Classes in other core packages lead to rejection.
- Endpoints live under `/api/plugins/<id>/` and only answer while the plugin runs.
- Plugins use interfaces instead of core entities. Own entities store IDs instead of relations to core entities.
- Plugins do not replace implementations of the core. Only the extension points listed above may be implemented.
- Requirements such as versions of plugin API, server and client and dependencies are checked before any code is loaded.

## Getting started

1. [The first plugin](getting-started.md) walks through a complete server plugin.
2. [Server plugins](server-plugins.md) describes all extension points.
3. [Client parts](client-plugins.md) and [Levels ui and native](ui-native.md) describe the client side.
4. [Signing and distribution](signing-distribution.md) covers publishing.
5. [The example plugins](examples.md) serve as templates.

<!-- page nav -->

---

[‹ Tests and diagnostics](../client/testing.md) · [Contents](../README.md) · [The first plugin ›](getting-started.md) · [Deutsch](../../de/plugins/overview.md)
