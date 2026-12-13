# Beispiele für Execution Plans

[English](README.md) · [Execution Plans](../../de/administration/execution-plans.md)

Unter **Game Executors** kann ein neuer Executor importiert werden. Dafür die Runtimes in der Reihenfolge verknüpfen, die sein `_comment` nennt, und ihn an die eigene Umgebung anpassen. Siehe [Execution Plans](../../de/administration/execution-plans.md).

> **Hinweis**
>
> Fream ist nicht für Raubkopien. Spielende sollten nur eigene Spiele spielen und Schlüssel oder Firmware nur von eigenen Geräten verwenden. Der Fream Steam Emulator entfernt keinen Kopierschutz, er ersetzt nur die Steam-API. Spiele, die Steam erwarten, starten damit auf Fream. Der Kopierschutz von Steam kann mit dem Fream Steam Emulator nicht umgangen werden.

| Datei | Für | Runtimes |
|---|---|---|
| [ge-proton-10-6.json](ge-proton-10-6.json) | Windows-Spiele ohne Steam, gestartet über Proton | 0 `GE-Proton10-6` |
| [fream-steam-emulator-ge-proton-10-6.json](fream-steam-emulator-ge-proton-10-6.json) | Windows-Spiele mit dem Fream Steam Emulator, gestartet über Proton | 0 `GE-Proton10-6` |
| [fream-steam-emulator-umu-ge-proton-10-6.json](fream-steam-emulator-umu-ge-proton-10-6.json) | Dasselbe, gestartet über umu in einer Container-Runtime | 0 `GE-Proton10-6`, 1 `umu-launcher` |
| [melonds.json](melonds.json) | Spiele des Emulators melonDS | 0 melonDS 1.1 |
| [ryujinx.json](ryujinx.json) | Spiele des Emulators Ryujinx | 0 Ryujinx, 1 `prod.keys`, 2 Firmware |
| [azahar.json](azahar.json) | Spiele des Emulators Azahar | 0 Azahar |

## Proton

Runtime 0 ist das Releasearchiv `GE-Proton10-6.tar.gz`. Der Plan entpackt es einmal, legt bei der Installation pro Spiel ein Prefix an und startet das Spiel mit `proton run`. Er passt für Windows-Spiele, die Steam nicht brauchen, bspw. DRM-freie Spiele.

- **Pfadvariablen** benennen die Windows-Ordner im Prefix, etwa `{DOCUMENTS}`, `{APPDATA}` oder `{SAVED_GAMES}`.
- **Speichereinträge** bringt der Plan nicht mit. Jedes Spiel nennt seine eigenen, etwa `{APPDATA}/Teeworlds`.

## Fream Steam Emulator mit Proton

Runtime 0 ist wieder `GE-Proton10-6.tar.gz`. Der Plan erweitert den Proton-Plan mit den Schritten für den Fream Steam Emulator.

- **Pfadvariablen** wie beim Proton-Plan. Ein Speichereintrag eines Spiels nennt dann nur einen Pfad wie `{DOCUMENTS}/My Games/Spiel A`.
- **Der Speichereintrag `steam-emu`** kommt zu den Einträgen des Spiels hinzu. Er synchronisiert `{APPDATA}/GSE Saves`, wo der Emulator-Erfolge, Statistiken und die Cloud-Dateien des Spiels ablegt.
- **Bei jedem Start** schreibt der Plan den Fream-Namen und die ID des Spielers, das Fream-Profilbild und die Adressen der Lobby in den Ordner `settings` des Emulators, damit sich die Spiele einer Lobby finden. Der Ordner wird nach dem Spiel gelöscht und nie hochgeladen.

Die Steam-Bibliotheken des Spiels müssen durch die des Fream Steam Emulators ersetzt sein. Siehe [Fream Steam Emulator](../../de/steam-emulator/overview.md).

## Fream Steam Emulator mit umu

Runtime 0 ist wieder `GE-Proton10-6.tar.gz`, Runtime 1 das `.tar` Archiv von `umu-launcher` aus dem Repository `Open-Wine-Components/umu-launcher`. umu startet Proton in einer Container-Runtime, die 32-Bit-Bibliotheken wie FreeType selbst mitbringt. Das Gerät braucht dann nur noch den 32-Bit-Grafiktreiber.

- umu lädt die Container-Runtime mit etwa 800 MB in den Runtime-Ordner. Der Plan erledigt das schon bei der Installation, damit der erste Start nicht wartet.
- `GAMEID` ist `umu-0`, damit `PROTON_LOG=1` in den Startoptionen ein Log schreibt.
- `WINEPREFIX` ist der Prefix-Ordner selbst. Mit dem Proton-Plan angelegte Prefixe funktionieren weiter.
- umu braucht Python 3.10 oder neuer auf dem Gerät.

Alles andere ist wie beim Proton-Plan. Siehe [Windows-Spiele mit umu](../../de/administration/execution-plans.md#windows-spiele-mit-umu).

## melonDS

Runtime 0 ist das Zip-Archiv `melonDS-1.1-appimage-x86_64.zip` aus den Releases von `melonDS-emu/melonDS`, so hochgeladen, wie es ist. melonDS nutzt sein eigenes freies BIOS, Dateien von einem Gerät sind demnach nicht nötig.

- **Spielstände** liegen in `{PREFIX_PATH}/saves` und werden von jedem melonDS Executor eines Spiels geteilt (Gruppenschlüssel `melonds`). Die Konfiguration mit der Steuerung gilt pro Gerät für alle melonDS Spiele.
- **Mehrspieler** läuft über das lokale Drahtlosspiel der Spiele. Ein Spieler wählt **Multiplayer > Host LAN game**, die anderen **Multiplayer > Join LAN game** und wählen den Host aus der Liste oder verbinden sich direkt mit seiner Adresse. Der Spielername ist der Fream-Name. Danach wird wie im lokalen Spiel gespielt.

## Ryubing

Getestet wurde der Plan mit Ryubing 1.3.3. Dessen Linux-Build `ryujinx-1.3.3-linux_x64.tar.gz` wird als Runtime 0 hochgeladen. Runtime 1 ist die Datei `prod.keys` des eigenen Geräts, Runtime 2 die Firmware des eigenen Geräts als `.tar.gz` oder `.zip` seiner NCA-Dateien. Der Plan entpackt sie einmal beim Laden der Runtime in deren Ordner `firmware` und kopiert die NCA-Dateien bei der Installation eines Spiels in dessen Prefix.

- **Jedes Spiel** bekommt einen eigenen Datenordner `{PREFIX_PATH}` mit Konfiguration, Schlüsseln, Firmware, Spielständen und Profil.
- **Der Profilname** ist der Fream-Name mit 1 bis 10 Zeichen. Die Profil-ID bleibt gleich, also bleiben auch die Spielstände.
- **Updates und DLC** liegen neben der Spieldatei oder in Ordnern darunter, etwa `Updates` und `DLC`. Das Skript `fream-ryujinx-content.py` registriert sie vor jedem Start. Ohne Python 3 auf dem Gerät werden sie übersprungen.
- **Mehrspieler** läuft in einer Lobby im Modus `ldn_mitm` auf der Netzwerkschnittstelle des Fream-LANs. Die Spiele finden sich per UDP-Broadcast auf Port 11452. Kein Server und kein Dialog sind nötig, im Spiel das lokale Spiel wählen, der Host erstellt die Gruppe und die anderen treten bei.
- **Controller** starten mit der Tastatur als Spieler 1. Den Controller einmal pro Gerät unter **Options > Settings > Input** einstellen. Mit F4 kann das Menü im Vollbild geöffnet werden.
- **Cloud Saves** ersetzen die Einträge des Spiels. `saves` ist `bis/user`, geteilt von jedem Ryujinx-Executor des Spiels (Gruppenschlüssel `ryujinx`). `config` ist `Config.json`, eine Konfiguration mit den Controllern pro Gerät für alle Ryujinx-Spiele.
- `Config.json` wird für Ryubing 1.3.3 geschrieben.

## Azahar

Runtime 0 ist `azahar.AppImage` aus den Releases von `azahar-emu/azahar`. Getestet mit Version 2127.0.1.

- **Spieldateien**, die entschlüsselt sind, starten direkt. Entschlüsselte CIA-Pakete werden bei der Installation des Spiels ins Prefix installiert, Grundspiel, Updates und DLC, jedes Paket unterhalb des Spielordners. Verschlüsselte Pakete lehnt Azahar ab, außer die AES-Schlüssel des eigenen Geräts liegen in `{PREFIX_PATH}/data/azahar-emu/sysdata/aes_keys.txt`.
- **Spielstände** des gestarteten Spiels werden mit `{PREFIX_PATH}/saves` verknüpft, seine Zusatzdaten mit `{PREFIX_PATH}/extdata`. Beides teilen alle Azahar-Executoren des Spiels (Gruppenschlüssel `azahar`), die Konfiguration gilt pro Gerät. Azahar legt den Ordner seiner virtuellen SD-Karte beim ersten Start an. Eine Spieldatei, die nicht als Paket installiert wurde, wird daher ab dem zweiten Start verknüpft, ihre Spielstände des ersten Starts werden dann übernommen.
- **Mehrspieler** nutzt das lokale Drahtlosspiel der Spiele. Der Host der Lobby startet im Hintergrund den Raumserver von Azahar (Port 24872). Direct Connect ist bei jedem Spieler mit der Adresse des Hosts und seinem Fream-Namen ausgefüllt. Im Spiel Strg+Umschalt+C drücken oder **Multiplayer > Direct Connect** öffnen und verbinden, der Host ebenso. Danach finden sich die Spiele wie im lokalen Spiel.
