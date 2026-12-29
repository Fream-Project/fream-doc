# Signieren und Verteilen

## Signaturen

Plugins laufen mit den Rechten des Servers, Client-Teile der Stufen ui und native mit den Rechten des Clients. Eine Signatur belegt die Herkunft einer Jar und dass sie seither nicht verändert wurde.

| Signaturstatus | Was der Server tut |
|---|---|
| `SIGNED_TRUSTED` | Lädt das Plugin. |
| `SIGNED_UNKNOWN_KEY` | Wartet auf die Bestätigung eines Admins für genau diese Jar. |
| `UNSIGNED` | Wie ein unbekannter Schlüssel. |
| `SIGNATURE_INVALID` | Lehnt die Jar ab. |

Signaturen nutzen Ed25519 über die SHA256 der Jar. Die Signaturdatei `<jar>.sig` liegt neben der Jar.

## Ein Schlüsselpaar erzeugen

Das Signierwerkzeug ist Teil der Jar der Plugin-API aus den [Releases von fream-backend](https://github.com/Fream-Project/fream-backend/releases) und benötigt keine weiteren Abhängigkeiten.

```bash
java -cp fream-plugin-api-0.8.0.jar org.fream.plugin.tools.PluginSigner keygen ~/fream-keys meinname
```

Es entstehen `meinname.key` als privater Schlüssel, der geheim bleiben muss und nie committet werden darf, und `meinname.pub` als öffentlicher Schlüssel für Server-Admins.

## Eine Jar signieren

```bash
java -cp fream-plugin-api-0.8.0.jar org.fream.plugin.tools.PluginSigner sign \
  target/fream-hello-plugin-1.0.0.jar ~/fream-keys/meinname.key ~/fream-keys/meinname.pub
```

Daraus entsteht `fream-hello-plugin-1.0.0.jar.sig`. Signiert wird **nach** dem letzten Build, da jede Änderung an der Jar die Signatur ungültig macht.

Der Fingerprint eines öffentlichen Schlüssels lässt sich ebenfalls anzeigen.

```bash
java -cp fream-plugin-api-0.8.0.jar org.fream.plugin.tools.PluginSigner fingerprint ~/fream-keys/meinname.pub
```

## Schlüssel auf dem Server hinterlegen

- `meinname.pub` wird nach `plugins/trusted-keys/` des Servers kopiert. Der Dateiname dient als Name des Schlüssels.
- Fream vertraut standardmäßig keinem Schlüssel. Ein Repository kann seinen Schlüssel im Katalog nennen, der Admin bestätigt ihn einmal beim Hinzufügen des Repositorys (siehe unten).

## Installieren

| Weg | Vorgehen |
|---|---|
| Upload | Jar und `.sig` im Plugin-Menü hochladen, danach Neustart |
| Manuell | Beide Dateien nach `plugins/staging/` kopieren, danach Neustart |
| Repository | Siehe unten |

## In einem Repository veröffentlichen

Ein Repository ist ein JSON-Katalog auf einem beliebigen Webserver, dessen Adresse Admins im Plugin-Menü eintragen.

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
      "author": "Your name",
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

| Feld | Bedeutung |
|---|---|
| `format` | Immer `fream-plugin-repository-v1`. |
| `publicKey` | Optional. Der Inhalt der `.pub` Datei des Schlüssels, mit dem die Plugins signiert sind. Admins bestätigen seinen Fingerabdruck beim Hinzufügen des Repositorys, danach muss jede Jar daraus mit diesem Schlüssel signiert sein. |
| `kind` | `server`, `client` oder `client-server`. Erscheint im Plugin-Menü. |
| `versions` | Alle Versionen. Der Server nimmt die höchste, die zu seinen Versionen passt. |
| `dependencies` | Plugin-ID zu Versionsbereich. Fehlende Abhängigkeiten werden mit installiert. |
| `url`, `sha256` | Die Jar und ihre Prüfsumme. Eine Jar mit anderer Prüfsumme wird abgelehnt. |
| `signatureUrl` | Die `.sig` Datei. |
| `permissions` | Rechte dieser Version, angezeigt vor der Installation. |

Der Katalog darf standardmäßig bis zu 5 MB groß sein, einstellbar mit `plugin_catalog_max_mb`.

Den Fingerabdruck des Schlüssels zusätzlich auf einem zweiten Weg veröffentlichen, etwa in der README des Projekts, damit Admins ihn vergleichen können, bevor sie dem Repository vertrauen. Den Fingerabdruck liefert `PluginSigner fingerprint` (siehe oben). Nennt der Katalog später einen anderen Schlüssel, fragt jeder Server seinen Admin nach einer Bestätigung. Den Schlüssel also nur wechseln, wenn es sein muss, etwa nachdem er bekannt geworden ist.

### Updates

Admins können pro Plugin-Auto-Update einschalten. Zwei Minuten nach jedem Start und danach alle sechs Stunden sucht der Server im Repository, aus dem das Plugin kam, eine neuere passende Version und legt sie bereit. Das Update wird mit dem nächsten Neustart aktiv. Nutzer bestätigen eine neue Version des Client-Teils erneut.

<!-- page nav -->

---

[‹ Stufen ui und native](ui-native.md) · [Inhalt](../README.md) · [Die Beispiel-Plugins ›](examples.md) · [English](../../en/plugins/signing-distribution.md)
