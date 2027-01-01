# Plugin-System

Der Server lädt, prüft und verwaltet Plugins in mehreren Packages. Die Entwicklung eigener Plugins beschreibt das Kapitel [Plugins](../plugins/overview.md).

## plugin

Die Schnittstellen der Plugin-API und die Registry des Servers.

| Klasse | Seite | Aufgabe |
|---|---|---|
| `FreamPlugin` | API | Das Plugin mit `descriptor()`, `onEnable()` und `onDisable()`, eine Spring-Bean im Package des Plugins |
| `PluginDescriptor` | API | ID, Name, Version, Voraussetzungen, Abhängigkeiten, Rechte, Limits, Client-Teil, Konfigurationsseite. |
| `PluginManifest` | API | Die Datei `fream-plugin.properties` in der Jar. Wird gelesen, bevor Code des Plugins geladen wird. |
| `SemVer`, `VersionRange` | API | Versionen und Bereiche wie `>=0.1.0 <0.2.0`. |
| `PluginApi` | API | Version der Plugin-API. |
| `PermissionDefinition`, `LimitDefinition`, `PermissionContributor` | API | Rechte und Limits von Plugins. |
| `RequiresPermission`, `PermissionCheck`, `CurrentUserAccess` | API | Prüfungen in Endpunkten und der aktuelle Nutzer. |
| `PluginMessenger` | API | Nachrichten an die Clients eines Nutzers schicken. Zugestellt als Systemnachricht `plugin.<id>.<type>`. |
| `PluginSignature` | API | Ed25519-Signaturen über die SHA256 der Jar. |
| `PluginRegistry` | Server | Findet alle `FreamPlugin` Beans, prüft sie, schaltet sie in der Reihenfolge der Abhängigkeiten ein und schaltet sie um. Der Schalter ist die Einstellung `plugin.<id>.enabled`. |
| `PluginChecks` | Server | Die Regeln, die ein Plugin erfüllen muss. Reine Logik, jede Regel einzeln getestet. |
| `PluginCodeRules` | Server | Prüft die Klassen eines Plugins per Reflection, ohne sie auszuführen. Keine Klassen in Kern-Packages, Entities nur im eigenen Schema und ohne Beziehungen zu Kern-Entities. |
| `ClientOnlyPlugin` | Server | Steht für eine Jar mit `type=client` ohne Java-Code. |
| `PluginEndpointInterceptor` | Server | Schließt Endpunkte von Plugins, die nicht laufen. |
| `PluginAssetController` | Server | Liefert die Dateien aus `fream-admin/` und `fream-client/` eines laufenden Plugins. |

Ein Plugin hat einen der Zustände `ENABLED`, `DISABLED`, `WAITING_FOR_DEPENDENCY` (eingeschaltet, aber ein benötigtes Plugin ist nicht ENABLED) und `REJECTED` (Voraussetzungen nicht erfüllt).

![Package plugin](../../diagrams/backend-plugin.svg)

## plugin.launch

Alles, was vor dem Start von Spring passiert, und der Plugin-Ordner.

| Klasse | Aufgabe |
|---|---|
| `PluginDirectory` | Der Ordner `plugins/` neben `data/` oder der Ordner aus `FREAM_PLUGINS_DIR`. |
| `PluginLauncher` | Übernimmt Jars aus `staging/`, prüft Signaturen und Bestätigungen, Manifeste, Versionen und Abhängigkeiten. Entscheidet, welche Jars auf den Class Path kommen. Schreibt `state.json`. |
| `PluginBootstrap` | Führt den Launcher aus und baut den Class Loader. Ein kaputter Plugin-Ordner hält den Server nie auf. |
| `LaunchState`, `LaunchRecord` | Inhalt von `state.json` mit Jar, Prüfsumme, Signaturstatus, Bestätigungen, Problemen und Warnungen pro Plugin |
| `SignatureStatus` | `SIGNED_TRUSTED`, `SIGNED_UNKNOWN_KEY`, `UNSIGNED`, `SIGNATURE_INVALID`. |
| `PluginLaunchService` | Stellt dem Adminpanel die letzte Startentscheidung, die Prüfung vor einem Neustart und Bestätigungen bereit |
| `PluginUploadService` | Legt hochgeladene oder geladene Jars nach `staging/`. Eine neuere Jar ersetzt eine ältere bereitgelegte Jar desselben Plugins. |
| `PluginRepositoryService` | Repository-Kataloge, Installation mit Abhängigkeiten, Herkunft jedes Plugins, Auto-Update-Timer. |
| `PluginBeanNameGenerator` | Bean-Namen sind volle Klassennamen. So dürfen zwei Plugins Klassen mit demselben einfachen Namen haben. |

![Package plugin.launch](../../diagrams/backend-plugin-launch.svg)

## plugin.data

Daten von Plugins.

| Klasse | Aufgabe |
|---|---|
| `PluginSchema` | Jedes Plugin bekommt das Datenbankschema `plugin_<id>`. Dort liegen seine eigenen Entities. |
| `PluginSchemaInitializer`, `PluginDataConfig` | Laufen vor dem Mapping durch Hibernate. Sichern die Datenbank bei geänderten Plugins, legen Schemas an und führen die Migrationen aus `db/plugin/<id>/` aus. |
| `PluginDataStore`, `PluginDataStores` | Ein Key-Value-Speicher pro Plugin für kleine Daten, ohne eigene Tabellen. |
| `DatabaseBackupService` | Kopie der Datenbank vor Installationen und Updates, abgelegt in `plugins/backups/`. Liegt in `system.database` und sichert auch vor Migrationen des Kerns. |
| `PluginDataDeletionService` | Löscht Schema, Speichereinträge, Medien und Einstellungen eines ausgeschalteten Plugins |

![Package plugin.data](../../diagrams/backend-plugin-data.svg)

## plugin.client

Die Clientteile.

| Klasse | Aufgabe |
|---|---|
| `ClientManifest` | Liest `fream-client/plugin.json` mit Stufe, Titel, Seiten, Theme, Script, nativen Programmen und Netzwerkzielen und prüft Größen und Pfade |
| `ClientPluginController` | Liste der Plugins für einen Nutzer, der Client-Teil als Zip, Zustimmungen und Nutzereinstellungen. |
| `ClientPluginConsentEntity` | Die Antwort eines Nutzers zu einem Versionkey. |
| `ClientPluginSettingsEntity` | Einstellungen eines Nutzers für ein Plugin, ein JSON-Objekt bis 64 KB. |

Der **Versionkey** ist eine Prüfsumme der installierten Jar. Jede neue Jar ergibt einen neuen Key, Nutzer bestätigen also jede neue Version.

![Package plugin.client](../../diagrams/backend-plugin-client.svg)

## plugin.repository

Tabellen der Repositorys (`plugin_repositories`) und der Herkunft installierter Plugins (`plugin_origins`, mit dem Auto-Update-Schalter).

![Package plugin.repository](../../diagrams/backend-plugin-repository.svg)

## plugin.tools

`PluginSigner` ist ein Kommandozeilenwerkzeug in der Jar der Plugin-API. Es erzeugt Schlüsselpaare und signiert Jars. Siehe [Signieren und Verteilen](../plugins/signing-distribution.md).

![Package plugin.tools](../../diagrams/backend-plugin-tools.svg)

<!-- page nav -->

---

[‹ Features](features.md) · [Inhalt](../README.md) · [Klassendiagramme ›](diagrams.md) · [English](../../en/backend/plugin-system.md)
