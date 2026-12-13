# Quick Start

This guide sets up a Fream server and a client with a first game. Each step is described in detail in the following chapters.

## 1. Start the server

A Linux system with Java 26 is required. Start the server jar in its own folder.

Download the current version of the backend and run the following commands to create a folder and start the jar. The version in the example is 0.7.0, replace it with the current version.

```bash
mkdir -p /opt/fream && cd /opt/fream
java -jar fream-0.7.0.jar
```

On the first start the server creates the user `admin` and prints the password once to the terminal.

```
--- Admin Account Created ---
>>> User: admin
>>> Password: ...
--- !!! You should change it !!! ---
```

The server is then available on port 8080. Details in [Server on Linux](installation/server-linux.md).

### Configuration with application.properties

The default values are in the `application.properties` inside the jar. An `application.properties` of your own in the start folder next to the jar, here `/opt/fream/application.properties`, overrides single values. It only holds the entries that should differ and is read on the next start.

```properties
server.port=9000
app.jwt_expiration_ms=604800000
```

| Entry | Default | Effect |
|---|---|---|
| `server.port` | `8080` | HTTP port of the server and the admin panel |
| `app.jwt_expiration_ms` | `86400000` (24 hours) | How long a login is valid, in milliseconds |
| `app.jwt.secret` | empty | Token key of your own, alternatively through the environment variable `FREAM_JWT_SECRET`. Empty means the server creates one on the first start and stores it in `app.jwt.secret-file`. |
| `app.jwt.secret-file` | `./data/jwt.secret` | File of the created token key |
| `app.cors.allowed-origins` | Client and development servers | Web origins whose pages may call the API, alternatively through `FREAM_CORS_ORIGINS` |
| `server.request.header.forwarded.strategy` | `framework` | Evaluates the headers `X-Forwarded-Host`, `X-Forwarded-Proto` and `X-Forwarded-Port` behind a reverse proxy, see [Server on Linux](installation/server-linux.md#https) |
| `spring.datasource.url` | `jdbc:h2:file:./data/freamdb;...` | Location of the database, by default an H2 file in the folder `data` |
| `spring.servlet.multipart.max-file-size`, `spring.servlet.multipart.max-request-size` | `500MB` | Largest file for uploads, for example runtimes. Sizes set in the admin panel under **Settings** or as limits of the roles, for example `plugin_upload_max_mb` or `chat.attachment_mb`, cannot exceed this value. A larger upload is refused before that. |
| `springdoc.swagger-ui.enabled`, `springdoc.api-docs.enabled` | `true` | The API overview at `/swagger-ui/index.html` and `/v3/api-docs` |

Every entry can also be set as an option at start, for example `java -jar fream-0.7.0.jar --server.port=9000`. An option takes precedence over the file. Settings like the media folder, registration or provider keys are not in this file but are set in the admin panel under **Settings**.

## 2. Log in to the admin panel

Log in at `http://<server>:8080/` with the user `admin` and change the password in the profile afterwards.

## 3. Adjust the rights

Under **Roles**, open the role **USER** and check its rights. The user `admin` may do everything. Users with the role USER may not download games by default (`game.download`). If further users should install games, allow this right. Further rights such as chat, multiplayer or Remote Play are allowed by default and can be restricted there. See [Roles and rights](administration/roles-rights.md).

## 4. Prepare a game

Game folders are packed into chunks with `fream-packer.sh` from the repository. The target lies inside a library folder.

```bash
./fream-packer.sh pack ~/my-games/MyGame /srv/fream/games/MyGame
```

The scan looks up metadata by the folder name, so the folder should carry the name of the game.

## 5. Add and scan a library

Under **Libraries**, add the folder `/srv/fream/games` as a library and start a scan. Games that are not recognized automatically can be identified manually. See [Libraries and games](administration/libraries-games.md).

## 6. Create an executor

Under **Game Executors**, create an executor and link it with the game.

- A native Linux game needs a native executor whose plan runs `"{GAME_EXE}" {LAUNCH_OPTIONS}` in `ON_GAME_START`.
- A game for another system needs a runtime, for example a compatibility layer, which is added under **Runtimes** first.

See [Executors](administration/executors.md) and [Execution plans](administration/execution-plans.md).

## 7. Install the client

Install and start the Fream client, enter the server address, for example `http://192.168.13.12:8080`, and log in or register. Set a storage folder for games in the **Settings**. See [Client on Linux](installation/client-linux.md).

## 8. Play

Add the game from the catalog to the library, install it and start it with **Play**. The client downloads the chunks, runs the install steps and launches the game.

> **Tip**
>
> If a step of the execution plan fails, the client shows the phase, step, field and cause. Common causes are wrong paths or missing or misconfigured runtimes.
## Next steps

- create users or open the registration, see [Users and registration](administration/users.md)
- define rights, see [Roles and rights](administration/roles-rights.md)
- set up cloud saves, see [Cloud saves](administration/save-games.md)

<!-- page nav -->

---

[‹ Glossary](introduction/glossary.md) · [Contents](README.md) · [Requirements ›](installation/requirements.md) · [Deutsch](../de/quick-start.md)
