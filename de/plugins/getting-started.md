# Das erste Plugin

Dieses Beispiel zeigt Schritt für Schritt ein kleines Server-Plugin mit einem Endpunkt, der einen Gruß liefert, einer Einstellung für den Text und einem Recht für den Aufruf. Die Plugin-ID ist `hello`.

Als Ausgangspunkt eignet sich eine Kopie des Repositorys `fream-example-plugin`, in der Name, ID und Package angepasst werden, siehe [Die Beispiel-Plugins](examples.md).

## 1. Das Projekt

Ein Plugin ist ein Maven-Projekt in einem eigenen Repository, hier `fream-plugin-hello`. Abhängigkeiten, die der Server bereits mitbringt, sind `provided` und landen nicht in der Jar.

```xml
<project>
  <modelVersion>4.0.0</modelVersion>
  <parent>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-parent</artifactId>
    <version>4.2.0</version>
    <relativePath/>
  </parent>
  <groupId>org.example</groupId>
  <artifactId>fream-hello-plugin</artifactId>
  <version>1.0.0</version>

  <properties>
    <java.version>26</java.version>
    <fream.version>0.8.0</fream.version>
  </properties>

  <dependencies>
    <dependency>
      <groupId>org.fream</groupId>
      <artifactId>fream-plugin-api</artifactId>
      <version>${fream.version}</version>
      <scope>provided</scope>
    </dependency>
    <dependency>
      <groupId>org.springframework</groupId>
      <artifactId>spring-web</artifactId>
      <scope>provided</scope>
    </dependency>
  </dependencies>

  <build>
    <resources>
      <resource>
        <directory>src/main/resources</directory>
        <filtering>true</filtering>
      </resource>
    </resources>
  </build>
</project>
```

Die Spring Boot Parent POM liefert die Versionen von Spring und JUnit, dieselben wie im Server. `fream.version` ist die Server-Version, für die das Plugin gebaut wird. Das Filtering setzt `@project.version@` im Manifest auf die Version des Moduls.

## 2. Das Manifest

Der Server liest `src/main/resources/fream-plugin.properties`, **bevor** Code des Plugins geladen wird, und entscheidet anhand dieser Datei, ob er das Plugin lädt.

```properties
id=hello
name=Hello Plugin
version=@project.version@
requiredApi=>=0.3.0 <0.4.0
requiredBackend=>=0.8.0 <0.9.0
```

| Schlüssel | Bedeutung |
|---|---|
| `id` | 2 bis 40 Zeichen aus `a-z`, `0-9` und `-`, beginnend mit Buchstabe oder Ziffer |
| `version` | Semantische Version, zum Beispiel `1.2.0`. |
| `requiredApi` | Bereich der Plugin-API-Versionen. `GET /api/info` zeigt die Version eines Servers. |
| `requiredBackend` | Bereich der Server-Versionen. |
| `requiredClient` | Bereich der Client-Versionen, nur für Client-Teile. |
| `dependency.<id>` | Ein anderes Plugin, das laufen muss, mit Versionsbereich. |
| `optionalDependency.<id>` | Ein anderes Plugin, das zuerst geladen wird, wenn es da ist. |
| `type` | `client` für Plugins ohne Java-Code. |
| `clientRequired` | Mit `true` können Nutzer den Client-Teil nicht ablehnen. |

Bereiche nutzen `>=`, `>`, `<=`, `<` und `=`, durch Leerzeichen verbunden. Ein leerer Bereich heißt jede Version.

`requiredBackend` und `requiredClient` nennen die Fream-Version, mit der das Plugin funktioniert, nicht die Version des Plugins. Die ersten beiden Teile sind die Gesamtversion, bspw. `0.8` in `0.8.1`. Der letzte Teil zählt Fixes innerhalb dieser Version und darf sich zwischen Server und Client unterscheiden. `>=0.8.0 <0.9.0` nimmt daher jede 0.8-Version an. `fream.version` in `pom.xml` ist die Version von `fream-plugin-api`, gegen die das Plugin gebaut wird.

## 3. Die Plugin-Klasse

Das Package lautet `org.fream.plugins.<id>`, wobei `-` in der ID durch `_` ersetzt wird. Genau eine Spring-Bean implementiert `FreamPlugin`.

```java
package org.fream.plugins.hello;

import org.fream.plugin.FreamPlugin;
import org.fream.plugin.PermissionDefinition;
import org.fream.plugin.PluginDescriptor;
import org.fream.plugin.PluginManifest;
import org.springframework.stereotype.Component;

@Component
public class HelloPlugin implements FreamPlugin {

    private final PluginDescriptor descriptor = PluginManifest.ofJarOf(HelloPlugin.class)
            .toDescriptorBuilder()
            .author("Name")
            .description("Says hello")
            .permissions(new PermissionDefinition("plugin.hello.greet", "Greet",
                    "May call the greeting endpoint", true))
            .build();

    @Override
    public PluginDescriptor descriptor() {
        return descriptor;
    }

    @Override
    public void onEnable() {
        // Timer starten, Verbindungen öffnen
    }

    @Override
    public void onDisable() {
        // beenden, was onEnable gestartet hat
    }
}
```

`onDisable` läuft, wenn das Plugin ausgeschaltet wird, und auch beim Herunterfahren des Servers (Nutzer vor den Plugins, die sie brauchen), solange Datenbank und andere Dienste noch arbeiten. In `onEnable` gestartete Threads müssen dort enden.

`PluginManifest.ofJarOf(...)` liest das Manifest der eigenen Jar, sodass ID, Name und Version in Manifest und Code immer übereinstimmen.

Das Recht `plugin.hello.greet` ist standardmäßig erlaubt (`true`). Jedes Plugin bekommt außerdem automatisch `plugin.hello.use`.

## 4. Eine Einstellung

```java
@Component
public class HelloSettings implements SettingsContributor {

    public static final String GREETING = "plugin.hello.greeting";

    @Override
    public List<SettingDefinition> getInitialSettings() {
        return List.of(new SettingDefinition("Hello plugin: greeting", GREETING,
                SettingCategory.PLUGINS, "Hello"));
    }
}
```

Schlüssel von Plugin-Einstellungen beginnen mit `plugin.<id>.`. Der Server legt die Einstellung beim Start mit ihrem Standardwert an, Admins ändern sie hinter dem Zahnrad des Plugins.

## 5. Ein Endpunkt

```java
@RestController
public class HelloController {

    private final SettingsServiceInterface settings;

    public HelloController(SettingsServiceInterface settings) {
        this.settings = settings;
    }

    @GetMapping("/api/plugins/hello/greeting")
    @RequiresPermission("plugin.hello.greet")
    public Map<String, String> greeting() {
        return Map.of("greeting", settings.getSettingValueByKeyOr(HelloSettings.GREETING, "Hello"));
    }
}
```

- Der Pfad muss mit `/api/plugins/<id>/` beginnen.
- Der Endpunkt braucht einen Login und das Recht `plugin.hello.use`, der Server prüft beides. `@RequiresPermission` fügt weitere Rechte hinzu.
- Kern-Services werden über ihre Interfaces aus der Plugin-API injiziert.

## 6. Bauen

```bash
./mvnw package
```

Die Jar liegt in `target/`. Der Maven Wrapper kommt mit den Vorlagen.

Maven nimmt die Plugin-API aus dem lokalen Maven-Repository. Die Jar `fream-plugin-api-0.8.0.jar` aus den [Releases von fream-backend](https://github.com/Fream-Project/fream-backend/releases) kommt einmalig mit diesem Befehl dorthin.

```bash
mvn install:install-file -Dfile=fream-plugin-api-0.8.0.jar \
  -DgroupId=org.fream -DartifactId=fream-plugin-api -Dversion=0.8.0 -Dpackaging=jar
```

Die so erzeugte POM nennt keine Abhängigkeiten. Ein Plugin, das Jackson-Annotationen nutzt, trägt `com.fasterxml.jackson.core:jackson-annotations` selbst ein, die Version liefert der Spring-Boot-Parent. Alternativ baut `./mvnw install -DskipTests` in einem Klon von `fream-backend` die API und legt sie mit allen Abhängigkeiten in das lokale Maven-Repository. Tests, die Klassen des Servers laden, brauchen diesen Weg, weil er auch diese installiert.

## 7. Installieren und testen

1. Die Jar im Plugin-Menü hochladen oder nach `plugins/staging/` kopieren.
2. Den Server neu starten. Ein unsigniertes Plugin wartet auf eine Bestätigung über **Load anyway** und einen weiteren Neustart. Für die Veröffentlichung wird es signiert, siehe [Signieren und Verteilen](signing-distribution.md).
3. Den Endpunkt aufrufen.

```bash
curl -s https://fream.example.org/api/plugins/hello/greeting -H "Authorization: Bearer $TOKEN"
```

```json
{"greeting": "Hello"}
```

Startet das Plugin nicht, nennt das Plugin-Menü den Grund, etwa eine fehlende Voraussetzung, eine Abhängigkeit, eine verletzte Regel oder einen Fehler in `onEnable`.

<!-- page nav -->

---

[‹ Was Plugins können](overview.md) · [Inhalt](../README.md) · [Server-Plugins ›](server-plugins.md) · [English](../../en/plugins/getting-started.md)
