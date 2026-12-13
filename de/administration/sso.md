# Single Sign On

Fream unterstützt die Anmeldung über OpenID Connect Provider. Provider werden im Adminpanel unter **Settings** verwaltet und erfordern das Recht `admin.sso.manage`.

## Wie ein Login abläuft

1. Der Login zeigt die aktiven Provider mit Name und Banner.
2. Der Nutzer wählt einen. Der Browser öffnet die Login-Seite des Providers.
3. Nach dem Login schickt der Provider den Browser mit einem Code zurück zu Fream.
4. Der Server tauscht den Code gegen Tokens, prüft die Signatur des ID Tokens und liest die Nutzerinfos.
5. Der Server findet das Fream-Konto, das mit diesem Provider und diesem Subject verknüpft ist, oder legt eines an.
6. Die Rollen werden aus den Gruppen-Zuordnungen abgeglichen. Der Nutzer bekommt einen Fream-Token wie nach einem normalen Login.

Der Desktop-Client öffnet für die Schritte 2 und 3 den Browser des Systems und fragt den Server, bis die Anmeldung fertig ist.

## Einstellungen eines Providers

| Feld | Bedeutung |
|---|---|
| Name | Steht auf dem Login-Knopf. |
| Enabled | Nur aktive Provider erscheinen im Login. |
| OpenID Endpoint | Grundadresse des Providers. Fream liest dort `/.well-known/openid-configuration`. |
| Client-ID und Secret | Die Client-Registrierung beim Provider. |
| Additional Scopes | Scopes neben `openid`, `profile` und `email`, zum Beispiel einer, der die Gruppen liefert. |
| Role Claim | Pfad des Claims mit den Gruppen, zum Beispiel `groups` oder `realm_access.roles`. Ein Punkt, der Teil eines Namens ist, wird als `\.` geschrieben. |
| Role Mappings | Gruppe des Providers zu Fream-Rolle. Gruppennamen werden ohne Beachtung der Groß und Kleinschreibung verglichen. |
| Allow new users | Legt beim ersten Login ein Fream-Konto an. Ist die Option aus, können sich nur bereits verknüpfte Konten anmelden. |
| Assign default roles | Neue Konten bekommen zusätzlich die Rollen für neue Nutzer. |
| Require mapped group | Nur Nutzer mit mindestens einer zugeordneten Gruppe dürfen sich anmelden. |
| Banner | Bild auf dem Login-Knopf. |

### Erweiterte Schalter

Diese Schalter sind für Provider gedacht, die vom Standard abweichen.

| Schalter | Wirkung |
|---|---|
| Disable HTTPS discovery | Erlaubt die Discovery über einfaches HTTP, für Tests im lokalen Netz. |
| Disable pushed authorization | Nutzt keine Pushed Authorization Requests, auch wenn der Provider sie anbietet. |
| Do not validate endpoints | Akzeptiert Endpunkte auf einem anderen Host als der eingetragenen Adresse. |
| Do not validate issuer | Akzeptiert einen Issuer-Namen, der von der Adresse abweicht. |
| Do not load profile | Nutzt nur den ID Token, ohne den Userinfo Endpunkt. |
| Scheme and port override | Schreibt die Adressen aus der Discovery um, für Provider hinter einem Proxy, die interne Adressen melden. |

## Rollen aus Gruppen

Bei jedem Login werden die Rollen, die von diesem Provider stammen, genau auf die zugeordneten gesetzt. Von Hand vergebene Rollen und Rollen anderer Provider bleiben. Der letzte Admin verliert die Admin-Rolle nie durch einen Abgleich. Eine fehlerhafte Zuordnung lässt sich über ein Konto mit Passwort-Login korrigieren.

## Fehler beim Login

| Code | Bedeutung |
|---|---|
| `NEW_USERS_DISABLED` | Das Konto gibt es noch nicht, und der Provider erlaubt keine neuen Nutzer. |
| `NO_MAPPED_GROUP` | Der Provider verlangt eine zugeordnete Gruppe, und der Nutzer hat keine. |
| `ACCOUNT_LOCKED`, `NO_ROLE` | Das Fream-Konto ist gesperrt oder hat keine Rolle. |

SSO-Konten können sich nicht mit Passwort anmelden. Schnelles Anmelden auf anderen Geräten funktioniert.

## Redirect-Adressen

Beim Provider wird die folgende Adresse als Redirect URI eingetragen, mit der eigenen Serveradresse.

- `https://fream.example.org/api/sso/client-callback` für den Desktop-Client
Eigene Integrationen, die den Login mit `POST /api/sso/callback/{providerId}` abschließen, tragen ihre eigene Redirect-Adresse ein.

<!-- page nav -->

---

[‹ Rollen und Rechte](roles-rights.md) · [Inhalt](../README.md) · [Einstellungen ›](settings.md) · [English](../../en/administration/sso.md)
