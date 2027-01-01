# Server plugins

All types for server plugins come from the module `fream-plugin-api`.

## Services of the core

Plugins receive the service interfaces of the plugin API through constructor injection, just like the core.

```java
@Service
public class LibraryReport {
    private final GameServiceInterface games;
    private final OwningGameServiceInterface owned;

    public LibraryReport(GameServiceInterface games, OwningGameServiceInterface owned) {
        this.games = games;
        this.owned = owned;
    }

    public int countFor(UUID userId) {
        return owned.findByUserUUID(userId).size();
    }
}
```

Services return domain interfaces such as `Game` or `User`, never entities. Services reject objects created by the plugin itself, these have to be loaded through the services.

`GameServiceInterface.findById` and `findAllByProviderIdentifier` return games completely loaded, so they can be read outside of a transaction too, for example in an event listener. `findAllByProviderIdentifier(provider, id)` finds every game with this id at the provider, because several games may carry it, for example the versions of one game for different platforms. `Game.getPlatformId()` names the platform of a game, `PlatformServiceInterface` lists the platforms of the server. `GameServiceInterface.summaries()` returns id, title, platform, library, folder and provider ids of every game, for overviews.

## Current user and rights

```java
@GetMapping("/api/plugins/hello/me")
public ResponseEntity<?> me() {
    return currentUser.currentUserId()                      // CurrentUserAccess
            .map(id -> ResponseEntity.ok(Map.of(
                    "canGreet", permissions.has(id, "plugin.hello.greet"),   // PermissionCheck
                    "maxItems", permissions.limit(id, "plugin.hello.items"))))
            .orElseGet(() -> ResponseEntity.status(401).build());
}
```

- `@RequiresPermission("plugin.hello.greet")` on a method or class needs all named rights.
- Rights and limits of a plugin are named `plugin.<id>.<name>` and are declared in the descriptor (`.permissions(...)`, `.limits(...)`) or through a `PermissionContributor`.
- `plugin.<id>.use` exists for every plugin. Without it a user has no access to the plugin.

## Events

```java
@Component
public class WelcomeListener implements FreamEventListener<CoreEvents.UserCreated> {
    @Override
    public Class<CoreEvents.UserCreated> eventType() {
        return CoreEvents.UserCreated.class;
    }

    @Override
    public void onEvent(CoreEvents.UserCreated event) {
        // use event.userId() and load required data through the services
    }
}
```

Events are delivered after the triggering transaction committed, each listener independently of the others. The core reports, among others, created and deleted users, online and offline state, friendships, added, changed and removed games, finished scans, games added to a library, start and end of game sessions, stored and deleted media and new save archives.

## Settings

- `SettingsContributor` declares settings with key `plugin.<id>.<name>` and default value, in the category `SettingCategory.PLUGINS` or an own category `SettingCategory.of("plugin.<id>")`.
- `SettingValidator` checks values before they are saved and rejects them with a message.
- Values are read through `SettingsServiceInterface.getSettingValueByKeyOr(key, fallback)`.
- `SettingUpdatedEvent` tells about changes.
- Keys, tokens and passwords are declared with `SettingDefinition.secret(...)`. The API never sends their value, the admin panel shows only whether one is set. A plugin reads the value of its own secret settings (`plugin.<id>.*`) only. For secrets of the core or of other plugins it gets the fallback, `findAll` lists them without value, and `SettingUpdatedEvent` carries no value for them.

> **Warning**
>
> Server plugins run as Java code in the same process as the core. The rules for secrets stop access through the services of the core and through the API, also from the admin pages of plugins, which work with the login of the admin. A plugin that deliberately reads the database directly is not stopped by them. Only install plugins with a trusted signature.
## Packing games

`GamePackerInterface` packs a folder into the chunks with `manifest.sha256` that libraries hold, with the script `fream-packer.sh` of the core. `pack(source, target, chunkSize, tmpDir, output)` needs an empty or missing target, `verify(packed, output)` checks checksums and archives, `output` gets the lines of the script as progress. Both block until the script ends, interrupting the thread stops it. `missingTools()` names programs the server lacks.

## Active tasks

`TaskProgressServiceInterface` shows work of a plugin in the list of active tasks at the top of the admin panel. `startTask(name, message, link)` adds an entry, `sendUpdate(name, message)` changes its text and `finishTask(name, message)` removes it. The name must be unique among the running tasks. `link` is a path inside the admin panel (one slash at the start, for example `/plugin/<id>/<page>#/route`) that a click on the entry opens. A part after `#/` reaches the page of the plugin as its own route. Other links are ignored.

## Sandbox

`SandboxInterface.run(job, output)` runs a program that is not trusted, see the section Sandbox under [Requirements](../installation/requirements.md). A `Job` names the command, the `Mount`s (folder of the server, path in the sandbox, read only, writable or an overlay), environment variables, the start folder, network, a virtual display (`DISPLAY` is set), a timeout and limits for memory and CPU. Mounts cannot cover the system folders of the sandbox. `Mount.overlay(host, inside, changes)` shows a folder writable while it stays as it is on the server. What the job writes lands in `changes`, and a later job with the same `changes` sees it again. It works where `Status.overlays()` says so (bubblewrap 0.11 and Linux 5.11), elsewhere the job is refused. `Result` carries the exit code, whether the timeout ended it and whether a program reached the memory limit (`outOfMemory`, the exit code alone would mislead then), `output` gets every line. Interrupting the thread ends the program with everything it started.

`status(refresh)` tells whether jobs can run, whether limits and a display are possible and what is missing. A job that asks for something the server cannot do fails with `SandboxUnavailableException`, it never runs without the protection.

## Importing games

`GameImportInterface.importPackage(request)` takes a finished package into a library and creates its game directly from the provider id, without the guessing of a scan. The `ImportRequest` names the package folder, the library, the folder name in the library, provider and id of the game, the start file, the platform (empty for the default of the library), the executors and whether the package is checked first. `removeGame(gameId, deleteFiles)` takes a game out of its library again, with its folder or without, under the same lock as imports and scans.

1. Everything is checked before anything moves, and the metadata is loaded from the provider. A wrong request ends with `IllegalArgumentException`, a damaged package with `PackerException`, the package stays where it was.
2. On the same file system the package is renamed into the library. Otherwise it is copied into a hidden folder of the library first and then renamed, the original goes afterwards. Scans skip hidden folders.
3. Folder and game are created in one transaction. Scans and imports run one after the other, so a scan never sees a folder without its game.
4. The new game is announced with `GameAdded` and returned completely loaded.

## Providers

A plugin can provide metadata, GIF or runtime providers by extending one of the abstract classes. The provider is a Spring bean and appears in the admin panel like a built in one.

```java
@Component
public class MyMetadataProvider extends AbstractGameApiProvider {
    @Override public String getProviderName() { return "my-provider"; }
    @Override public Set<GameApiCapability> getCapabilities() { return Set.of(/* ... */); }
    @Override public List<GameResultForm> findGames(String name, int limit) { /* search */ }
    @Override public ProviderGame getGameDetailsById(String id) { /* details */ }
    @Override public String buildMediaUrl(String mediaId, MediaCategory category) { /* url */ }
}
```

Providers declare their own settings, such as an API key, and automatically get a switch for enabling them.

## Data

### Key value store

A key value store is available for small amounts of data without own tables.

```java
PluginDataStore store = dataStores.forPlugin("hello");      // PluginDataStores
store.put("visits", userId.toString(), "{\"count\": 3}");
Optional<String> json = store.get("visits", userId.toString());
```

Collections may have up to 100 characters, keys up to 200 and values up to one million characters.

### Own tables

Each plugin has its own database schema `plugin_<id>` (`PluginSchema.of(id)`) containing its entities.

```java
@Entity(name = "hello_Visit")
@Table(name = "visit", schema = "plugin_hello")
public class Visit {
    @Id private UUID id;
    private UUID userId;        // ID instead of a relation to the core entity
    private int count;
}
```

- Entity names need the prefix of the plugin, as they must be unique across the server.
- Join tables and collection tables also live in the own schema.
- Relations to entities of the core or other plugins are not allowed, IDs are stored instead.
- Flyway migrations live in the jar under `db/plugin/<id>/V1__description.sql` and run in the own schema before Hibernate reads the entities. Hibernate creates no tables. A plugin with entities but without migrations is rejected.

The server backs up the database before every install and update. "Delete data" in the plugin menu removes schema, store entries, media and settings of the plugin.

### Media

Plugins store files through `MediaServiceInterface` with own categories `MediaCategory.of("plugin.<id>.<name>")`. Media with an owner are readable by that owner only, media without an owner by all logged in users. The size is limited by `plugin_media_max_mb`.

## Messages to clients

```java
messenger.send("hello", userId, "ping", "{\"text\": \"Pong\"}");   // PluginMessenger
```

The message reaches all clients of the user as system message `plugin.hello.ping`. The client part receives it with `fream.on('message', ...)`. Messages are only sent while the plugin runs. A client that does not fetch them within a minute misses them.

## Notifications

Notifications reach the user even when the user is offline. The server keeps them until a client has shown them. The client shows them like its own notifications, a click opens the link.

```java
notifier.notify("hello", userId, PluginNotification.of(          // PluginNotifier
        Map.of("de", "Fertig", "en", "Done"),                     // title per language
        Map.of("de", "Der Export ist bereit.", "en", "The export is ready."))
        .withLink("/screens/catalog/game/" + gameId));           // optional, a page of the client
```

- The client takes the text of its language, else English, else the first one.
- Titles have at most 200 characters, texts at most 2000. Links must start with `/screens/`.
- At most 100 notifications stay per user, above that the oldest ones are dropped.
- Clients that are online get them at once, the others fetch them at the next start with `GET /api/notifications` and confirm each with `DELETE /api/notifications/{id}`.
- "Delete data" removes the notifications of the plugin, deleting a user removes the notifications of that user.

## Dependencies

Dependencies on other plugins are declared in the manifest. `PluginRegistryInterface.isEnabled(id)` shows whether an optional dependency is currently running.

### Events between plugins

Plugins do not share classes. They exchange plain data through `PluginEvent`. The sender uses `PluginEvents.publish(type, data)`. The core sets the sending plugin from the calling code, so no plugin can send in the name of another. The type consists of a to z, digits, dots, underscores and hyphens, at most 64 characters. The data may hold text, numbers, true and false, null, lists and maps with text keys, at most 16384 characters as JSON. It is copied and cannot be changed afterwards.

```java
// sender, plugin requests
events.publish("request.accepted", Map.of("provider", "IGDB", "externalId", "100", "platformId", platformId));

// receiver, any plugin
@Component
public class AcceptedListener implements FreamEventListener<PluginEvent> {
    public Class<PluginEvent> eventType() { return PluginEvent.class; }
    public void onEvent(PluginEvent e) {
        if (!e.pluginId().equals("requests") || !e.type().equals("request.accepted")) return;
        // e.data().get("externalId") ...
    }
}
```

Events of plugins are delivered like those of the core, after the commit of the current transaction. When the sending plugin is not installed, its events simply never come, so an optional dependency needs no further code.

## Admin page

An own configuration page is set in the descriptor.

```java
.configPage("index.html")    // file in fream-admin/ of the jar
```

The admin panel shows it behind the gear icon, served under `/api/plugins/<id>/admin/`. Without an own page, the gear shows a form with the settings of the plugin.

After loading, the admin panel sends the page a message with `postMessage`.

```json
{"type": "fream:init", "pluginId": "hello", "token": "<login of the admin>", "theme": "dark"}
```

The page only accepts messages from its own origin, because page and admin panel share the origin. With the token it calls its own endpoints and the API of the core. It saves settings of the plugin with `POST /api/settings/set?key=<key>&value=<value>`, which runs the `SettingValidator` of the plugin first. The right to manage plugins is enough for that. `fream-example-plugin` contains a complete page in `fream-admin/index.html`.

The message may arrive before a module script of the page runs. A small classic script in the `<head>` should therefore catch it first and keep it until the module is ready.

### Own pages in the navigation

Pages admins work with regularly get an own entry in the navigation of the admin panel.

```java
.adminPages(AdminPage.of("requests", "Requests", "requests.html", RIGHT_MANAGE)   // key, title, file, right
        .withBadge("manage/badge"))                                               // optional: counter
```

| Field | Meaning |
|---|---|
| Key | `a-z`, `0-9` and `-`, unique within the plugin. The page lives in the admin panel under `/plugin/<id>/<key>`. |
| Title | Text of the entry. |
| File | The page in `fream-admin/` of the jar. |
| Right | A right of the plugin or an `admin.*` right of the core. Only admins with this right see the entry. The endpoints of the page check it themselves. |
| Counter | An endpoint of the plugin relative to `/api/plugins/<id>/` that answers `{"count": n}`. When n is above 0, the number stands next to the entry. |

The page gets the same message `fream:init` as the configuration page, with `page` in addition. The admin panel asks for the counter every 30 seconds. After a change the page sends `window.parent.postMessage({type: 'fream:badge'}, location.origin)`, then the admin panel asks at once. `GET /api/admin/plugin-pages` returns the entries the logged in admin may see. An endpoint of a plugin must not live below `/api/plugins/<id>/admin/`, the server serves the files of `fream-admin/` there.

## Code rules

Before enabling a plugin the server checks these rules and rejects plugins that violate them, stating the reason.

- All classes live in `org.fream.plugins.<id>` or below, or in own packages outside `org.fream`.
- Endpoints live only under `/api/plugins/<id>/`.
- Entities live in the own schema and have no relations to foreign entities.
- Plugin beans do not implement interfaces of Fream for which the core has its own bean. Allowed are the extension points `FreamPlugin`, `ExternalApiProvider`, `SettingsContributor`, `SettingValidator` and `PermissionContributor`. `FreamEventListener` is also permitted, as the core has no own listener beans.

Two conventions additionally keep plugins working across updates.

- Libraries provided by the server (Spring, Jackson, plugin API) are included as `provided`. The server provides only Jackson 3 (`tools.jackson.core:jackson-databind`). The annotations still come from `com.fasterxml.jackson.annotation`.
- Code is compiled with `-parameters`, which the parent POM already sets, so Spring knows the parameter names.

<!-- page nav -->

---

[‹ The first plugin](getting-started.md) · [Contents](../README.md) · [Client parts ›](client-plugins.md) · [Deutsch](../../de/plugins/server-plugins.md)
