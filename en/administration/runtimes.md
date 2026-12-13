# Runtimes

Runtimes are files that games need in addition to their own files, such as a compatibility layer, an emulator, firmware or keys. The server stores them as media, and clients download them when needed.

## Runtime from a source

A **runtime source** is the release page of a code repository. The server lists its releases and downloads the selected one.

1. Under **Runtimes**, add a source with name, provider, repository identifier (such as `owner/project`) and category.
2. Open the source to show the latest releases.
3. Select a release. The download runs in the background with a progress display.

The combination of name, category and version is unique.

## Uploading a runtime

Files without a release page are uploaded with name, version and category. The server stores the content unchanged under an ID of its own, the extension is kept. What the client does with the file is defined by the steps in `ON_RUNTIME_INSTALL` of the executor.

## Installation in the client

The client downloads each runtime once per user and server and then runs `ON_RUNTIME_INSTALL`. The downloaded file is available under a name of its own with the original extension as `{DOWNLOADED_ENTITY_n}`, the target folder as `{RUNTIME_PATH_n}`, where `n` is the position of the runtime in the executor.

If several executors use the same runtime, the client runs the steps of each executor for it. For every runtime it records for which executors and which state of their steps it is set up. If an executor is added later or its `ON_RUNTIME_INSTALL` steps change, the runtime counts as not set up for it and is downloaded again. In the executor settings it then shows as "Not Set Up for This Executor". If the setup fails, the client removes the runtime folder again so that it does not count as installed.

| File | Typical step |
|---|---|
| `.tar`, `.tar.gz`, `.tar.xz`, `.zip` | `UNPACK_ARCHIVE` with `{DOWNLOADED_ENTITY_0}`. The target is the runtime folder unless a working directory is set. The client detects the kind of archive from its content, not from the extension. |
| Other files | `EXECUTE_COMMAND`, for example `cp "{DOWNLOADED_ENTITY_1}" "{RUNTIME_PATH_1}/firmware.bin"` |
| Files without extension | Copied like any other file |

When unpacking a zip archive the client stops if an entry leads out of the target folder or a link points to a place outside it. It does not keep SUID, SGID and sticky bits.

## Deleting

Runtimes still used by an executor cannot be deleted. Users remove runtimes from their device in the client under **Settings > Runtime Manager**.

<!-- page nav -->

---

[‹ Executors](executors.md) · [Contents](../README.md) · [Execution plans ›](execution-plans.md) · [Deutsch](../../de/administration/runtimes.md)
