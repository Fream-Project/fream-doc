# Signing and distribution

## Signatures

Plugins run with the rights of the server, client parts of the levels ui and native with the rights of the client. A signature proves the origin of a jar and that it has not been changed since.

| Signature status | What the server does |
|---|---|
| `SIGNED_TRUSTED` | Loads the plugin. |
| `SIGNED_UNKNOWN_KEY` | Waits for the confirmation of an admin for exactly this jar. |
| `UNSIGNED` | Like an unknown key. |
| `SIGNATURE_INVALID` | Refuses the jar. |

Signatures use Ed25519 over the SHA256 of the jar. The signature file `<jar>.sig` lies next to the jar.

## Create a key pair

The signing tool is part of the plugin API jar from the [releases of fream-backend](https://github.com/Fream-Project/fream-backend/releases) and requires no further dependencies.

```bash
java -cp fream-plugin-api-0.8.0.jar org.fream.plugin.tools.PluginSigner keygen ~/fream-keys myname
```

This creates `myname.key` as private key, which must be kept secret and never committed, and `myname.pub` as public key for server admins.

## Sign a jar

```bash
java -cp fream-plugin-api-0.8.0.jar org.fream.plugin.tools.PluginSigner sign \
  target/fream-hello-plugin-1.0.0.jar ~/fream-keys/myname.key ~/fream-keys/myname.pub
```

This creates `fream-hello-plugin-1.0.0.jar.sig`. Signing happens **after** the last build, as every change of the jar invalidates the signature.

The fingerprint of a public key can be shown as well.

```bash
java -cp fream-plugin-api-0.8.0.jar org.fream.plugin.tools.PluginSigner fingerprint ~/fream-keys/myname.pub
```

## Registering a key on the server

- `myname.pub` is copied into `plugins/trusted-keys/` of the server. The file name serves as name of the key.
- Fream trusts no key by default. A repository can name its key in the catalog, the admin confirms it once when adding the repository (see below).

## Install

| Method | Procedure |
|---|---|
| Upload | Upload jar and `.sig` in the plugin menu, then restart |
| Manual | Copy both files to `plugins/staging/`, then restart |
| Repository | See below |

## Publish in a repository

A repository is a JSON catalog on any web server whose address admins add in the plugin menu.

```json
{
  "format": "fream-plugin-repository-v1",
  "name": "My plugins",
  "publicKey": "MCowBQYDK2VwAyEA...",
  "plugins": [
    {
      "id": "hello",
      "name": "Hello Plugin",
      "description": "Says hello",
      "author": "Author name",
      "kind": "server",
      "versions": [
        {
          "version": "1.0.0",
          "requiredApi": ">=0.3.0 <0.4.0",
          "requiredBackend": ">=0.8.0 <0.9.0",
          "requiredClient": "",
          "dependencies": {},
          "url": "https://plugins.example.org/hello/fream-hello-plugin-1.0.0.jar",
          "sha256": "9f2c...",
          "signatureUrl": "https://plugins.example.org/hello/fream-hello-plugin-1.0.0.jar.sig",
          "permissions": [
            {"key": "plugin.hello.greet", "name": "Greet", "description": "May call the greeting endpoint"}
          ]
        }
      ]
    }
  ]
}
```

| Field | Meaning |
|---|---|
| `format` | Always `fream-plugin-repository-v1`. |
| `publicKey` | Optional. The content of the `.pub` file of the key the plugins are signed with. Admins confirm its fingerprint when they add the repository, then every jar from it must be signed by this key. |
| `kind` | `server`, `client` or `client-server`. Shown in the plugin menu. |
| `versions` | All versions. The server picks the highest one that fits its versions. |
| `dependencies` | Plugin id to version range. Missing dependencies are installed too. |
| `url`, `sha256` | The jar and its checksum. A jar with another checksum is refused. |
| `signatureUrl` | The `.sig` file. |
| `permissions` | Rights of this version, shown before the install. |

The catalog may be up to 5 MB by default, set by `plugin_catalog_max_mb`.

Publish the fingerprint of the key on a second way as well, for example in the README of the project, so admins can compare it before they trust the repository. The fingerprint comes from `PluginSigner fingerprint` (see above). When the catalog later names another key, every server asks its admin to confirm the change, so change the key only when it has to be, for example after it leaked.

### Updates

Admins can switch on auto update per plugin. Two minutes after each start and then every six hours, the server looks for a newer compatible version in the repository the plugin came from and stages it. The update becomes active with the next restart. Users confirm a new client part version again.

<!-- page nav -->

---

[‹ Levels ui and native](ui-native.md) · [Contents](../README.md) · [The example plugins ›](examples.md) · [Deutsch](../../de/plugins/signing-distribution.md)
