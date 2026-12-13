# License

Fream is licensed under **Creative Commons Attribution NonCommercial ShareAlike 4.0 International** (`CC BY-NC-SA 4.0`). The text is in the file `LICENSE` in the root of the repository.

License text at https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode

## Provisions

| Topic | Provision in the license |
|---|---|
| Use and extend | The work may be copied, shared and changed. |
| Non commercial only | NonCommercial excludes any use primarily intended for commercial advantage or monetary compensation. |
| Same license | ShareAlike requires changed versions to be shared under the same license. |
| Attribution | Attribution requires naming Fream and its author, a link to the license and an indication of changes. |
| Protection | A violation terminates the license automatically (section 6). Any further use then infringes copyright, so the author can demand cessation and damages under German copyright law (§ 97 UrhG), for example in the amount of a usual license fee. If the license is reinstated after a fix, claims from earlier violations explicitly remain. |

## Parts with their own license

| Part | License | Reason |
|---|---|---|
| Repository `fream-steam-emulator` | LGPL 3.0 | Fork of gbe_fork, whose license continues to apply to changes |
| Dependencies such as Spring, Tauri, Svelte and GStreamer | Own licenses | Remain unchanged and are listed in the release |

## Marking in the repositories

| Place | Entry |
|---|---|
| `LICENSE` | Notice on scope and exceptions, followed by the full license text |
| `NOTICE` | Author, license and parts with their own license |
| `pom.xml` of `fream-backend` and of every plugin | Section `licenses`, in `fream-backend` inherited by all modules |
| `package.json` and `Cargo.toml` of `fream-client`, `admin_frontend/package.json` | Field `license` with `CC-BY-NC-SA-4.0` |
| `tauri.conf.json` | Field `license` of the bundle, used for the license field of the RPM package |

<!-- page nav -->

---

[‹ Building and using](../steam-emulator/building.md) · [Contents](../README.md) · [AI usage ›](ai-usage.md) · [Deutsch](../../de/project/license.md)
