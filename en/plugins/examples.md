# The example plugins

Three repositories serve as working templates for own plugins. Every own plugin gets a repository of its own. Every file is commented in detail, and the comments explain each building block where it is used.

| Repository | Kind | Level | Shows |
|---|---|---|---|
| `fream-example-plugin` | server and client | sandbox | endpoints with rights and a limit, a validated setting, key value store, event listener, messages to clients, every docking place for pages, configuration page |
| `fream-example-ui-plugin` | client only | ui | areas, page replacement, notification interception, navigation entry, device settings |
| `fream-example-native-plugin` | client only | native | an own program with JSON lines, started from a box in the settings |

## Use as a template

For a plugin with server code, `fream-example-plugin` is the starting point. Its id appears in two places only, all paths, keys and rights are built from the constant `ExamplePlugin.ID`.

1. Copy or fork the repository. `fream.version` in `pom.xml` is the server version the plugin is built for.
2. Change `artifactId` and `name` in `pom.xml`.
3. Choose an id and set it in `fream-plugin.properties` and in `ExamplePlugin.ID`.
4. Move the Java files to the package `org.fream.plugins.<id>`, with `_` instead of `-` in the id.
5. Rename the classes and delete the parts that are not needed.
6. Adjust `title` in `fream-client/plugin.json`.

A test fails as long as manifest and `ExamplePlugin.ID` name different ids. Outside this repository an own parent POM replaces the one of Fream, then `fream-plugin-api` and Spring need a version. A plugin with a client part only, of level ui or native, works the same with the matching example module.

## `fream-example-plugin`

```
fream-example-plugin/
  pom.xml
  src/main/java/org/fream/plugins/example/
    ExamplePlugin.java            descriptor, id, rights, limit, client part, configuration page
    ExampleSettings.java          setting plugin.example.greeting with a check of its values
    ExampleController.java        endpoints below /api/plugins/example/
    ExampleNotes.java             notes per user in the key value store
    ExampleWelcomeListener.java   welcome note for new users (event UserCreated)
  src/main/resources/
    fream-plugin.properties
    fream-client/
      plugin.json                 level sandbox, all five docking places
      fream-plugin-sdk.js
      page.html                   own page with greeting, ping and notes
      game.html                   panel on game pages
      settings.html               section in the settings with a user setting
      background.html             invisible, turns messages into toasts
      style.css
    fream-admin/
      index.html                  configuration page in the admin panel
  src/test/java/...               tests without a server
```

### Endpoints

| Endpoint | Right | Purpose |
|---|---|---|
| `GET /hello` | `plugin.example.greet` | greeting from the setting |
| `POST /ping` | only `plugin.example.use` | message to all clients of the user |
| `GET /notes` | `plugin.example.notes` | notes of the user and their limit |
| `POST /notes` | `plugin.example.notes` | add a note, 409 when the limit is reached |
| `DELETE /notes/{id}` | `plugin.example.notes` | delete an own note |
| `GET /stats` | `plugin.example.stats` | statistics for the configuration page |

All paths are below `/api/plugins/example/`. The rights `greet` and `notes` are allowed by roles that follow the defaults. `stats` is denied by default and therefore only reachable for the admin role and roles that allow it explicitly. The limit `plugin.example.max_notes` is 20 notes and can be changed per role.

### Flows

The example shows the complete way between client part, own backend and core.

1. The page of the plugin calls `fream.api('/hello')` and shows the greeting from the setting.
2. The button calls `POST /api/plugins/example/ping`. The controller sends a message to all clients of the user with `PluginMessenger`, and the background page shows it as a toast.
3. The page adds notes with `fream.api('/notes', {method: 'POST', body: {text}})`. The controller asks `PermissionCheck` for the limit and stores the note through `ExampleNotes`.
4. When a user is created, `ExampleWelcomeListener` writes a first note for them.
5. On the configuration page an admin sees the statistics and changes the greeting. `ExampleSettings` rejects empty and too long values with a message.

### Tests

`ExamplePluginTest` runs without a server. The key value store is replaced by an in memory variant. The tests check descriptor, namespaces, the check of the setting, notes with limit and the event listener.

```bash
./mvnw test
```

## `fream-example-ui-plugin`

```
fream-example-ui-plugin/
  src/main/resources/
    fream-plugin.properties   type=client
    fream-client/
      plugin.json             level ui, script ui.js
      ui.js
```

`ui.js` inserts a box into `library.top`, a label into `navbar.end` and a switch into `settings.top`, marks notifications and adds a navigation entry. With the switch on, it replaces the downloads page through `fream.pages.replace('/screens/downloads', ...)`. The switch is a device setting, and a reload applies it. The end of the file lists the other calls of level ui.

Sign it with a trusted key or confirm it in the plugin menu, see [Signing and distribution](signing-distribution.md).

## `fream-example-native-plugin`

```
fream-example-native-plugin/
  src/main/resources/
    fream-plugin.properties   type=client
    fream-client/
      plugin.json             level native, program for linux-x86_64 and linux-aarch64
      ui.js                   box in the settings with start, ping and stop
      bin/helper.sh           the program
```

`helper.sh` is a shell script and therefore runs on every Linux without a compiler. A real plugin ships a compiled program per platform. After its start the script reports `{"type":"ready"}`, answers `{"type":"ping"}` with `{"type":"pong", ...}` and ends on `{"type":"quit"}`. It writes log lines to stderr, which the client stores in `stderr.log` in the data folder. On stop the client ends the program without a warning, so a program saves important data right away.

## Build all three

Each repository builds on its own, the jar lies in `target/`.

```bash
./mvnw package
```

## Test

1. Upload the jars in the plugin menu or copy them to `plugins/staging/`, signed jars together with their `.sig` file. Signing is optional, see [Signing and distribution](signing-distribution.md).
2. Restart the server. Confirm unsigned jars with **Load anyway** and restart the server again.
3. Log in to the client and accept the plugins in the consent dialog.
4. Check the results in the library (example ui), in the settings (all three), in the navigation (own page with notes) and in the admin panel behind the gear icon of the first example.

<!-- page nav -->

---

[‹ Signing and distribution](signing-distribution.md) · [Contents](../README.md) · [Overview ›](../steam-emulator/overview.md) · [Deutsch](../../de/plugins/examples.md)
