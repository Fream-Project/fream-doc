# Bibliotheken und Spiele

## Spiele packen

Der Server erwartet Spiele in Chunks mit Manifest. Erzeugt werden sie mit dem Skript `fream-packer.sh` aus dem Repository, das die Dateien in komprimierte Chunks von standardmäßig etwa 50 MB aufteilt und die SHA256-Prüfsummen in `manifest.sha256` schreibt.

```bash
# Ordner packen
./fream-packer.sh pack <Spielordner> <Bibliothek>/<Spielname> [Chunkgröße]
# Zip-Datei packen
./fream-packer.sh pack-zip <spiel.zip> <Bibliothek>/<Spielname> [Chunkgröße]
# gepackten Ordner prüfen
./fream-packer.sh check <Bibliothek>/<Spielname>
# wieder entpacken
./fream-packer.sh unpack <Bibliothek>/<Spielname> <Ziel>
```

- Ein einzelner oberster Ordner in der Eingabe wird entfernt, damit die Spieldateien an der Wurzel liegen.
- Dateien über der Chunkgröße werden in Teile aufgeteilt (`chunk_0003.tar.gz.part000`, `...part001`).
- Symbolische Links bleiben Links. Ein Link auf einen Ordner wird als Link gepackt, der Ordner, auf den er zeigt, für sich.
- `FREAM_TMPDIR` legt ein anderes temporäres Verzeichnis fest.
- Der Exit Code ist nur bei Erfolg 0. `check` schlägt bei falscher Prüfsumme oder beschädigtem Archiv fehl.
- Der Server nutzt dasselbe Script. Es wird beim Bauen in die Server-Jar kopiert, Plugins packen über `GamePackerInterface` also im selben Format.

Ergebnis

```
/srv/fream/games/
    My Game/
        chunk_0001.tar.gz
        chunk_0002.tar.gz
        manifest.sha256
```

> **Hinweis**
>
> Der Ordnername sollte dem Namen des Spiels entsprechen, da der Scan die Metadaten anhand des Ordnernamens sucht.

## Bibliothek anlegen

Unter **Libraries** wird eine Bibliothek mit Namen, Ordnerpfad und optional einer Standard [Plattform](platforms.md) für die Spiele angelegt, die ihr Scan findet. Der Server benötigt Leserechte auf den Ordner. Zu jeder Bibliothek entsteht das Inhaltsrecht `content.library.<id>`, über das sich alle Spiele der Bibliothek für bestimmte Rollen ausblenden lassen.

## Scan

Ein Scan gleicht die Ordner der Bibliothek mit den bekannten Spielen ab.

1. Neue Ordner werden zu Spielen mit der Standard-Plattform der Bibliothek. Die Metadaten stammen vom Haupt-Provider (Einstellung `main_game_api_provider`). Treffer unter der Mindestübereinstimmung aus `needed_confidence_level` (Standard 90 Prozent) werden verworfen.
2. Spiele, deren Ordner nicht mehr existiert, werden entfernt.
3. Bereits gescannte Ordner bleiben unverändert.
4. Versteckte Ordner (Name beginnt mit einem Punkt) werden übersprungen.

Spiele ohne passenden Treffer bleiben unidentifiziert und lassen sich von Hand zuordnen. Außerdem lassen sich Spiele mit **Ignore** ignorieren. Das Spiel wird entfernt und der Scan überspringt seinen Ordner künftig. Unter **Libraries** lässt sich der Eintrag eines ignorierten Ordners jederzeit wieder entfernen, der nächste Scan nimmt ihn dann wieder auf.

## Spiele bearbeiten

| Aktion | Beschreibung |
|---|---|
| Identifizieren | Suche beim Provider und Übernahme von Titel, Beschreibung, Jahr, Genres und Bildern |
| Bearbeiten | Titel, Beschreibung, Erscheinungsjahr, Genres, [Plattform](platforms.md) und Startdatei (`execPath`, relativ zum Spielordner) |
| Bilder | Cover, Logo, Banner, Screenshots und Trailer vom Provider |
| Tags | Gruppierung von Spielen, pro Rolle erlaubbar oder verbietbar |
| Executoren | Verknüpfung mit einem oder mehreren Executoren, der erste ist der Standard |
| Spielstand-Einträge | Orte für Cloud Saves, siehe [Cloud Saves](save-games.md) |
| Ignorieren | Markiert einen Ordner, der kein Spiel ist |

## Sichtbarkeit

Ein Spiel erscheint im Katalog, wenn der Nutzer das Recht `store.view` hat und weder die Bibliothek noch ein Tag des Spiels durch eine Rolle verboten ist. Nutzer mit `admin.games.manage` sehen alle Spiele. Versteckte Spiele verhalten sich in der API wie nicht vorhandene.

<!-- page nav -->

---

[‹ Das Adminpanel](admin-panel.md) · [Inhalt](../README.md) · [Plattformen ›](platforms.md) · [English](../../en/administration/libraries-games.md)
