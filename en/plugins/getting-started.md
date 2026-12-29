# The first plugin

This example shows step by step a small server plugin with an endpoint that returns a greeting, a setting for the text and a right for calling it. The plugin id is `hello`.

A copy of the repository `fream-example-plugin` with adjusted name, id and package is a good starting point, see [The example plugins](examples.md).

## 1. The project

A plugin is a Maven project in its own repository, here `fream-plugin-hello`. Dependencies the server already provides are `provided` and are not packed into the jar.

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

The Spring Boot parent provides the versions of Spring and JUnit, the same as in the server. `fream.version` is the server version the plugin is built for. Filtering fills `@project.version@` in the manifest with the version of the module.

## 2. The manifest

The server reads `src/main/resources/fream-plugin.properties` **before** any code of the plugin is loaded and decides based on this file whether to load the plugin.

```properties
id=hello
name=Hello Plugin
version=@project.version@
requiredApi=>=0.3.0 <0.4.0
requiredBackend=>=0.8.0 <0.9.0
```

| Key | Meaning |
|---|---|
| `id` | 2 to 40 characters of `a-z`, `0-9` and `-`, starting with a letter or digit |
| `version` | Semantic version, for example `1.2.0`. |
| `requiredApi` | Range of plugin API versions. `GET /api/info` shows the version of a server. |
| `requiredBackend` | Range of server versions. |
| `requiredClient` | Range of client versions, only for client parts. |
| `dependency.<id>` | Another plugin that must run, with a version range. |
| `optionalDependency.<id>` | Another plugin that is loaded first if present. |
| `type` | `client` for plugins without Java code. |
| `clientRequired` | With `true` users cannot decline the client part. |

Ranges use `>=`, `>`, `<=`, `<` and `=`, joined by spaces. An empty range means any version.

`requiredBackend` and `requiredClient` name the Fream version the plugin works with, not the version of the plugin. The first two parts are the overall version, for example `0.8` in `0.8.1`. The last part counts fixes within that version and may differ between server and client. `>=0.8.0 <0.9.0` therefore accepts every 0.8 version. `fream.version` in `pom.xml` is the version of `fream-plugin-api` the plugin is built against.

## 3. The plugin class

The package is `org.fream.plugins.<id>`, with `-` in the id replaced by `_`. Exactly one Spring bean implements `FreamPlugin`.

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
        // start timers, open connections
    }

    @Override
    public void onDisable() {
        // stop what onEnable started
    }
}
```

`onDisable` runs when the plugin is switched off and also when the server shuts down (users before the plugins they need), while the database and the other services still work. Threads started in `onEnable` must end there.

`PluginManifest.ofJarOf(...)` reads the manifest of the own jar, so id, name and version always match between manifest and code.

The right `plugin.hello.greet` is allowed by default (`true`). Every plugin also gets `plugin.hello.use` automatically.

## 4. A setting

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

Keys of plugin settings start with `plugin.<id>.`. The server creates the setting with its default value at startup, and admins change it behind the gear icon of the plugin.

## 5. An endpoint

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

- The path must start with `/api/plugins/<id>/`.
- The endpoint needs a login and the right `plugin.hello.use`, the server checks both. `@RequiresPermission` adds more rights.
- Core services are injected through their interfaces from the plugin API.

## 6. Build

```bash
./mvnw package
```

The jar lies in `target/`. The Maven wrapper comes with the templates.

Maven takes the plugin API from the local Maven repository. The jar `fream-plugin-api-0.8.0.jar` from the [releases of fream-backend](https://github.com/Fream-Project/fream-backend/releases) gets there once with this command.

```bash
mvn install:install-file -Dfile=fream-plugin-api-0.8.0.jar \
  -DgroupId=org.fream -DartifactId=fream-plugin-api -Dversion=0.8.0 -Dpackaging=jar
```

The POM created that way names no dependencies. A plugin that uses Jackson annotations adds `com.fasterxml.jackson.core:jackson-annotations` itself, the Spring Boot parent provides the version. Alternatively `./mvnw install -DskipTests` in a clone of `fream-backend` builds the API and puts it into the local Maven repository with all dependencies. Tests that load the classes of the server need this way, because it also installs them.

## 7. Install and test

1. Upload the jar in the plugin menu or copy it to `plugins/staging/`.
2. Restart the server. An unsigned plugin waits for a confirmation through **Load anyway** and another restart. For publishing it is signed, see [Signing and distribution](signing-distribution.md).
3. Call the endpoint.

```bash
curl -s https://fream.example.org/api/plugins/hello/greeting -H "Authorization: Bearer $TOKEN"
```

```json
{"greeting": "Hello"}
```

If the plugin does not start, the plugin menu states the reason, such as a missing requirement, a dependency, a violated rule or an error in `onEnable`.

<!-- page nav -->

---

[‹ What plugins can do](overview.md) · [Contents](../README.md) · [Server plugins ›](server-plugins.md) · [Deutsch](../../de/plugins/getting-started.md)
