# Tests

All backend tests run through Maven.

```bash
cd fream-backend
./mvnw test
```

Single modules or test classes can be run selectively.

```bash
./mvnw test -pl fream-server -am -Dtest=PermissionResolutionTest -Dsurefire.failIfNoSpecifiedTests=false
```

## What is tested

| Area | Examples |
|---|---|
| Plugin API | Versions and ranges, manifests, signatures, descriptors, value types. Pure unit tests. |
| Controllers | Every endpoint through MockMvc with real Spring context, including the expected status codes. |
| Rights | `PermissionResolutionTest` (how rights are found), `RoleServiceEscalationTest` (rules against escalation), `PermissionHttpTest` (locked users with valid tokens), `EndpointProtectionTest` (no endpoint without protection). |
| Architecture | `ServiceContractTest` ensures that every service interface of the plugin API has exactly one implementation. `ForeignObjectsTest` checks that services reject foreign objects. |
| Plugin system | Checks, code rules, registry, launcher, repositories, data deletion, client parts, an end to end test with a real plugin jar. `ExamplePluginJarTest` loads the template `fream-example-plugin` signed onto a real server and checks each of its building blocks over HTTP. The example modules are therefore built before the server. The build also installs the classes of the server (classifier `classes`) and its test helpers (`test-jar`, with `TestLogin`, `PluginJars` and `PluginJarBuilder`), so plugin repositories can start a real server with their plugin in their own tests. |
| Social and multiplayer | Lobbies with many players at once, chats, friends, comments, devices. |
| Saves | Validation of entries and path variables, upload, restore, conflicts of kinds. |

## Test plugins

The folder `fream-server/src/test/java/org/fream/plugins/` holds small plugins that break the rules on purpose, for example through cyclic dependencies, errors at startup, endpoints outside their own path, classes in core packages or a too new API. The registry tests check that each of them is rejected with the right reason.

## Helpers

| Helper | Use |
|---|---|
| `@WithDefaultUser` | A logged in normal user with the rights the role USER gives by default. Kept in step with `CorePermissions` by a test. |
| `TestLogin.newUser(context)` | A real user with a real token, for tests against the running server. |
| `TestPriorities` | Free role priorities. The priority is unique and all tests share one database, so `block()` gives every test its own range of 100 values and `freeAbove` and `freeBelow` the next free value beside a role. |

## Tests that need extra data

`PlanTemplatesTest` checks execution plans from a folder outside the backend repository with the same checks as when a plan is saved. It is skipped unless `FREAM_TEST_PLAN_DIR` is set and then shows up in the build as a skipped test. For the example plans of `fream-doc` run it in `fream-backend`.

```bash
FREAM_TEST_PLAN_DIR=$PWD/../fream-doc/examples/execution-plans ./mvnw test -pl fream-server -Dtest=PlanTemplatesTest -Dsurefire.failIfNoSpecifiedTests=false
```

<!-- page nav -->

---

[‹ Class diagrams](diagrams.md) · [Contents](../README.md) · [Structure ›](../client/overview.md) · [Deutsch](../../de/backend/testing.md)
