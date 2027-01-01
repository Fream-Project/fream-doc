# Contributing and docs

## Documentation as part of every change

**Every change to Fream must update the documentation in the same change.** This applies to new endpoints, settings, rights and plugin features as well as to changed placeholders or screens. The affected pages in the repository `fream-doc` are updated in English and German.

The build generates the parts of the documentation that come from the code.

```bash
python3 tools/build.py
```

It generates the diagrams, the API reference, the tables of contents and the line at the end of every page. It fails when an endpoint in the code has no text in `tools/api/endpoints.txt`, a text belongs to an endpoint that no longer exists, or a body example is no valid JSON. Generated files are never edited by hand.

## Structure of the repository

The documentation is plain Markdown. `README.md` (English) and `README.de.md` (German) are the start page, `en/README.md` and `de/README.md` the tables of contents.

| Path | Content |
|---|---|
| `en/`, `de/` | The pages, same file names in both languages. The line at the end of every page with contents, previous and next page and the other language is generated. |
| `en/api/`, `de/api/` | API reference, one page per group. Generated. |
| `diagrams/` | SVG diagrams and their index. Generated. |
| `examples/` | Example execution plans with an explanation. |
| `tools/nav.json` | Sections and pages with their titles in both languages, the source of the tables of contents |
| `tools/api/endpoints.txt` | Texts of the API reference. |
| `tools/api/endpoints.generated.json` | Endpoints read from the code. Generated. |
| `tools/` | `build.py`, `gen_uml.py` (class diagrams), `gen_figures.py` (overview figures), `extract_api.py` (endpoints). |

Pages use the Markdown of GitHub. Links between pages are relative paths to the Markdown file, for example `[Roles](../administration/roles-rights.md)`. Notes are block quotes that start with a bold word such as **Note**, **Tip**, **Warning** or **Danger**.

## Rules for code

- Every visible text of the client is in the files under `fream-client/src/lib/i18n`.
- Client changes work on every Linux device. No special cases for single devices.
- First open an issue for a problem, then reproduce it and fix the code.
- During development no compatibility layers for old names or formats. Rename cleanly and update to new version standards. The database is the exception, see below.
- Test Oriented Development. Write tests with every code extension that test the added change.

## Database changes

From 0.8 on, every database of an older Fream version is updated when the server starts. All changes to the database schema happen in the Flyway migrations of the core:

```
fream-backend/fream-server/src/main/resources/db/migration/h2/
fream-backend/fream-server/src/main/resources/db/migration/postgresql/
```

- Every change to entities, tables, columns, indexes or stored data, for example a setting that is renamed or removed, needs a new migration `V<n>__fream_<version>_<what>.sql` with the next number.
- Released migrations are never changed, also not to fix them. A fix is a new migration!
- `V1__fream_0_7_0.sql` is the schema of 0.7.0. Databases of 0.7 without migration history are marked as V1 and only get the later migrations.
- The DDL of a changed entity can be taken from Hibernate. Start the server once on an empty database with `jakarta.persistence.schema-generation.scripts.action=create` and copy the relevant lines.
- Plugins keep their tables in their own schema with their own migrations under `db/plugin/<id>/`, see [Server plugins](../plugins/server-plugins.md).

## Tests before a change is done

```bash
(cd fream-backend && ./mvnw test)
(cd fream-client/src-tauri && cargo test --lib)
(cd fream-client && npm run check)
(cd fream-doc && python3 tools/build.py)
```

<!-- page nav -->

---

[‹ AI usage](ai-usage.md) · [Contents](../README.md) · [Deutsch](../../de/project/contributing.md)
