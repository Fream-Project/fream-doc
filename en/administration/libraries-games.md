# Libraries and games

## Packing games

The server expects games in chunks with a manifest. They are created with the script `fream-packer.sh` from the repository, which splits the files into compressed chunks of by default about 50 MB and writes the SHA256 checksums to `manifest.sha256`.

```bash
# pack a folder
./fream-packer.sh pack <game folder> <library>/<game name> [chunk size]
# pack a zip file
./fream-packer.sh pack-zip <game.zip> <library>/<game name> [chunk size]
# verify a packed folder
./fream-packer.sh check <library>/<game name>
# unpack again
./fream-packer.sh unpack <library>/<game name> <target>
```

- A single top level folder in the input is removed so that the game files sit at the root.
- Files larger than the chunk size are split into parts (`chunk_0003.tar.gz.part000`, `...part001`).
- Symbolic links stay links. A link to a folder is packed as link, the folder it points to on its own.
- `FREAM_TMPDIR` sets a different temporary directory.
- The exit code is 0 only on success. `check` fails on a wrong checksum or a damaged archive.
- The server uses the same script. It is copied into the server jar when building, so plugins pack in the same format through `GamePackerInterface`.

Result

```
/srv/fream/games/
    My Game/
        chunk_0001.tar.gz
        chunk_0002.tar.gz
        manifest.sha256
```

> **Note**
>
> The folder name should match the name of the game, as the scan looks up metadata by folder name.

## Adding a library

A library is added under **Libraries** with a name, a folder path and optionally a default [platform](platforms.md) for the games its scan finds. The server needs read access to the folder. Each library gets the content right `content.library.<id>`, which can be used to hide all games of the library from certain roles.

## Scan

A scan compares the folders of the library with the known games.

1. New folders become games with the default platform of the library. Metadata comes from the main provider (setting `main_game_api_provider`). Matches below the minimum confidence from `needed_confidence_level` (90 percent by default) are discarded.
2. Games whose folder no longer exists are removed.
3. Folders that were already scanned remain unchanged.
4. Hidden folders (name starting with a dot) are skipped.

Games without a suitable match stay unidentified and can be assigned manually. Games can also be ignored with **Ignore**. The game is removed and the scan skips its folder from then on. Under **Libraries** the entry of an ignored folder can be removed again at any time, the next scan then picks it up again.

## Editing games

| Action | Description |
|---|---|
| Identify | Search at the provider and take over title, description, year, genres and pictures |
| Edit | Title, description, release year, genres, [platform](platforms.md) and start file (`execPath`, relative to the game folder) |
| Pictures | Cover, logo, banner, screenshots and trailers from the provider |
| Tags | Grouping of games, can be allowed or denied per role |
| Executors | Link to one or more executors, the first one is the default |
| Save entries | Locations for cloud saves, see [Cloud saves](save-games.md) |
| Ignore | Marks a folder that is not a game |

## Visibility

A game appears in the catalog if the user has the right `store.view` and neither the library nor a tag of the game is denied by a role. Users with `admin.games.manage` see all games. Hidden games behave like missing ones in the API.

<!-- page nav -->

---

[‹ The admin panel](admin-panel.md) · [Contents](../README.md) · [Platforms ›](platforms.md) · [Deutsch](../../de/administration/libraries-games.md)
