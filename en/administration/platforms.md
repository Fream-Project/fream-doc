# Platforms

A platform is the system a game runs on natively, for example Windows, Linux or a console. Admins create platforms freely under **Platforms**. A new installation starts with Windows and Linux, which can be deleted like any other platform.

| Where | Meaning |
|---|---|
| Game | At most one platform per game, set under **Games** with **Edit**. The PC and the console version of the same title are two games with their own platform. |
| Library | Optional default platform. The scan gives it to the new games of the library, games already there keep theirs. |
| Executor | Optional list of the platforms the executor is suited for, for example an emulator for its console. Only a hint when choosing executors. |

A platform still used by a game, a library or an executor cannot be deleted. The page shows where each platform is used.

The platform of a game is not the system its executor runs on. That one is the field **Runs on** of the executor, see [Executors](executors.md).

The client shows the platform on the pages of a game and filters catalog and library by it. Plugins read the platforms through `PlatformServiceInterface`, for example to offer them to their users.

<!-- page nav -->

---

[‹ Libraries and games](libraries-games.md) · [Contents](../README.md) · [Executors ›](executors.md) · [Deutsch](../../de/administration/platforms.md)
