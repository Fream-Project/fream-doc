# Executors

An executor describes how the client runs a game. Several games can share one executor, and changes then apply to all of them.

## Fields

| Field | Meaning |
|---|---|
| Name | Shown to users when a game has several executors |
| Execution Type | **Native Execution** starts the game directly, **Custom** uses one or more runtimes |
| Runs on | System of the client the executor runs on (Linux, Windows, MacOS or Custom). The client only offers executors for its own system. |
| Suited for game platforms | Optional [platforms](platforms.md) the executor suits, for example a console for its emulator. Only a hint |
| Linked Runtimes | Ordered list of runtimes, available as `{RUNTIME_PATH_0}`, `{RUNTIME_PATH_1}` and so on |
| Tag | Short label shown with the executor. Empty means automatic. With runtimes it is the category of the first runtime, for example Proton, without runtimes Compatibility Layer. For native execution it is the system plus Native, for example Linux Native. |
| Execution Plan | Steps per phase, see [Execution plans](execution-plans.md) |

## Creating an executor

1. Under **Game Executors**, choose **Add New Executor**.
2. Set the name and execution type.
3. For executors with runtimes, select the runtimes in the right order. They must exist under [Runtimes](runtimes.md) first.
4. Write the execution plan or take it over with **Copy Execution Plan from Other Executor**. Plans can be exported and imported as JSON.
5. Save and link the executor with games under **Games**.

## Plans in the client

The client loads executors and plans from the server and keeps a copy per device. It takes over changes on the server with the next refresh. A plan can be adjusted locally under **Settings > Executor Manager**. The local version applies until the plan is loaded from the server again.

## Runtimes in the client

When a game is installed, the client checks which runtimes the executor needs and downloads missing ones first. Each runtime exists once per user and server and is shared by all games. After the download the steps of `ON_RUNTIME_INSTALL` run, for example to unpack the archive.

> **Tip**
>
> One executor per tool and version makes changes easier. A new version can then be tested on a few games first.

<!-- page nav -->

---

[‹ Platforms](platforms.md) · [Contents](../README.md) · [Runtimes ›](runtimes.md) · [Deutsch](../../de/administration/executors.md)
