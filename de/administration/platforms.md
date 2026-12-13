# Plattformen

Eine Plattform ist das System, auf dem ein Spiel nativ läuft, etwa Windows, Linux oder eine Konsole. Admins legen Plattformen unter **Platforms** frei an. Eine neue Installation beginnt mit Windows und Linux, die sich wie jede andere Plattform löschen lassen.

| Wo | Bedeutung |
|---|---|
| Spiel | Höchstens eine Plattform pro Spiel, gesetzt unter **Games** mit **Edit**. Die PC und die Konsolen-Fassung desselben Titels sind zwei Spiele mit eigener Plattform. |
| Bibliothek | Optionale Standard-Plattform. Der Scan gibt sie den neuen Spielen der Bibliothek, vorhandene Spiele behalten ihre. |
| Executor | Optionale Liste der Plattformen, für die der Executor geeignet ist, etwa ein Emulator für seine Konsole. Dient als Hinweis bei der Wahl von Executoren. |

Eine Plattform, die noch ein Spiel, eine Bibliothek oder ein Executor nutzt, lässt sich nicht löschen. Die Seite zeigt, wo jede Plattform genutzt wird.

Die Plattform eines Spiels ist nicht das System, auf dem sein Executor läuft. Das ist das Feld **Runs on** des Executors, siehe [Executoren](executors.md).

Der Client zeigt die Plattform auf den Seiten eines Spiels und filtert Katalog und Bibliothek danach. Plugins lesen die Plattformen über `PlatformServiceInterface`, etwa um sie ihren Nutzern anzubieten.

<!-- page nav -->

---

[‹ Bibliotheken und Spiele](libraries-games.md) · [Inhalt](../README.md) · [Executoren ›](executors.md) · [English](../../en/administration/platforms.md)
