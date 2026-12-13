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
- During development no compatibility layers for old names or formats. Rename cleanly and update to new version standards.
- Test Oriented Development. Write tests with every code extension that test the added change.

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
