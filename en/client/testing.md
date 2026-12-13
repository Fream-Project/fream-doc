# Tests and diagnostics

## Rust tests

The unit tests of the core live in `fream-client/src-tauri/tests/`, mirroring the folders of `src/`. Each test file is pulled into its module with `#[path]`, so tests can reach private functions.

```bash
cd fream-client/src-tauri
cargo test --lib
```

Some tests are marked `#[ignore]` because they need a real game, a template or a running server. They read their input from environment variables.

```bash
FREAM_TEST_PLAN=<plan.json> cargo test --lib example_plan_resolves -- --ignored --nocapture
```

| Area | Examples |
|---|---|
| Execution plans | placeholders, errors with suggestions, lobby steps, background commands, path variables |
| Launch options | `%command%`, environment variables, wrappers |
| Downloads | retries, pause, live thread count, damaged archives, safe unpacking of zip archives |
| Saves | two devices against a fake cloud, conflicts, per device archives, zip safety |
| Multiplayer | game bridge with a real TCP client as emulator, numeric ids |
| Plugins | cache, protocol paths, native runner |
| Screen sharing | input permissions in the status packet, same rules on streamer and viewer, controller assignment |

The capture helper has its own tests, for example for the detection of black pictures.

```bash
cd fream-client/fream-capture
cargo test --release
```

## Frontend checks

```bash
cd fream-client
npm run check
```

runs `svelte-check` with TypeScript over all components. It must report zero errors.

## Tests of the stream logic

```bash
cd fream-client
npm run test:stream
```

runs the tests in `fream-client/tests/stream/` with the test runner of Node. They check which input a viewer captures and forwards, the shortcuts of the viewer window and the steps on a black picture.

## End to end tests of the video transfer

```bash
cd fream-client
tests/stream-e2e/run.sh
```

starts an invisible desktop with `dbus-run-session` and `mutter --headless`. The running desktop stays untouched.

| Part | Checks |
|---|---|
| Capture | The real `fream-capture` records the virtual monitor through Mutter ScreenCast. Checked are switching between game and application, a black source with flag and the answer to picture requests on a static picture, each with H.264 and MJPEG. Every frame is decoded again and measured. |
| Viewer | The real `streamClient.ts` runs in WebKitGTK and receives a recording through the local WebSocket. Checked are display, packet loss, black pictures with and without flag, damaged data and the input permissions down to the packets that reach the streamer. |

Requires mutter, GStreamer with `videotestsrc`, `ximagesink`, `avdec_h264` and `jpegdec`, Python with dbus, gi, Xlib and websockets, and Node.js with the packages of the client.

## Logs

| Log | Where |
|---|---|
| Client terminal | stdout of the client. Lines have prefixes like `[ExecutionRunner]`, `[RunManager]`, `[GameBridge]`, `[Overlay]`. |
| Logs of the client | `<storage>/Client/logs/<kind>/`, for example `stream/` with one file per session and device for Remote Play and screen sharing. |
| Game logs | `<storage>/<server>/<user>/logs/`. |
| Capture helper | `<storage>/Client/logs/capture/capture-helper.log`. |
| UI blocks | `[jank]` lines in the terminal when the interface was blocked longer than 250 ms. |

<!-- page nav -->

---

[‹ Module diagrams](diagrams.md) · [Contents](../README.md) · [What plugins can do ›](../plugins/overview.md) · [Deutsch](../../de/client/testing.md)
