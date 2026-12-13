# Lizenz

Fream steht unter der Lizenz **Creative Commons Namensnennung, Nicht kommerziell, Weitergabe unter gleichen Bedingungen 4.0 International** (`CC BY-NC-SA 4.0`). Der Text liegt als Datei `LICENSE` in der Wurzel des Repositorys.

Lizenztext unter https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.de

## Regelungen

| Thema | Regelung in der Lizenz |
|---|---|
| Nutzen und erweitern | Das Werk darf kopiert, geteilt und verändert werden. |
| Nur nicht kommerziell | NonCommercial schließt jede Nutzung aus, die vorrangig auf kommerziellen Vorteil oder Vergütung zielt. |
| Gleiche Lizenz | ShareAlike verpflichtet dazu, veränderte Fassungen unter derselben Lizenz weiterzugeben. |
| Namensnennung | Attribution verlangt die Nennung von Fream und seinem Autor, einen Link zur Lizenz und einen Hinweis auf Änderungen. |
| Schutz | Ein Verstoß beendet die Lizenz automatisch (Abschnitt 6). Jede weitere Nutzung verletzt dann das Urheberrecht, sodass der Urheber nach § 97 UrhG Unterlassung und Schadensersatz verlangen kann, etwa in Höhe einer üblichen Lizenzgebühr. Lebt die Lizenz nach Behebung wieder auf, bleiben Ansprüche aus früheren Verstößen ausdrücklich bestehen. |

## Teile mit eigener Lizenz

| Teil | Lizenz | Grund |
|---|---|---|
| Repository `fream-steam-emulator` | LGPL 3.0 | Fork von gbe_fork, dessen Lizenz für Änderungen weiter gilt |
| Abhängigkeiten wie Spring, Tauri, Svelte und GStreamer | Eigene Lizenzen | Bleiben unverändert und werden im Release aufgeführt |

## Kennzeichnung in den Repositorys

| Ort | Eintrag |
|---|---|
| `LICENSE` | Hinweis zu Geltungsbereich und Ausnahmen, danach der vollständige Lizenztext |
| `NOTICE` | Autor, Lizenz und Teile mit eigener Lizenz |
| `pom.xml` von `fream-backend` und jedem Plugin | Abschnitt `licenses`, in `fream-backend` von allen Modulen geerbt |
| `package.json` und `Cargo.toml` von `fream-client`, `admin_frontend/package.json` | Feld `license` mit `CC-BY-NC-SA-4.0` |
| `tauri.conf.json` | Feld `license` des Bundles, genutzt für das Lizenzfeld des RPM-Pakets |

<!-- page nav -->

---

[‹ Bauen und nutzen](../steam-emulator/building.md) · [Inhalt](../README.md) · [Nutzung von KI ›](ai-usage.md) · [English](../../en/project/license.md)
