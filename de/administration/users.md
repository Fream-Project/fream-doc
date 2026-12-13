# Nutzer und Registrierung

## Kontoerstellung

| Weg | Beschreibung |
|---|---|
| Registrierung im Client | Mit Name und Passwort, sofern `registration_enabled` auf `true` steht |
| Adminpanel | Anlage durch einen Admin unter **Users** |
| Single Sign On | Anlage beim ersten Login über einen Provider, sofern dieser neue Nutzer erlaubt, siehe [Single Sign On](sso.md) |

Neue Konten erhalten alle Rollen mit der Option **Assign to new users**. Bei SSO-Konten können die Rollen stattdessen aus Gruppen-Zuordnungen stammen.

## Registrierung deaktivieren

Mit `registration_enabled` auf `false` blendet der Client die Registrierung aus, und der Server lehnt `POST /api/auth/register` mit `REGISTRATION_DISABLED` ab.

## Nutzerverwaltung

| Funktion | Beschreibung | Recht |
|---|---|---|
| Liste | Alle Nutzer mit ihren Rollen | `admin.users.view` |
| Anlegen, umbenennen, Passwort setzen, löschen | Der letzte Admin kann nicht gelöscht werden. | `admin.users.manage` |
| Rollen | Werden als Chips angezeigt, über das Kreuz entfernt und über einen Dialog hinzugefügt. Rollen aus SSO lassen sich hier nicht entfernen. | `admin.roles.manage` |
| Persönliche Anpassungen | Rechte und Limits nur für diesen Nutzer, mit Vorrang vor allen Rollen | `admin.roles.manage` |
| Sperren | Ein gesperrter Nutzer kann sich nicht anmelden, offene Sitzungen enden mit der nächsten Anfrage. | `moderation.users.lock` oder `admin.roles.manage` |
| Wirksame Rechte | Jedes Recht mit seiner Herkunft | `admin.users.view` |

Nutzer ohne Admin-Rolle verwalten nur Nutzer, deren höchste Rolle unter ihrer eigenen liegt. Siehe [Rollen und Rechte](roles-rights.md).

## Geräte

Jeder Client besitzt eine Geräte-ID und der Server merkt sich die Geräte jedes Nutzers. Im Client lassen sie sich unter **Einstellungen > Geräte** einsehen und entfernen, auf Wunsch zusammen mit den geräteeigenen Spielständen.

## Gesperrte Konten und Konten ohne Rolle

Nutzer ohne Rolle oder mit verbotenem Recht `account.login` können sich nicht anmelden. Der Login antwortet dann mit `NO_ROLE` beziehungsweise `ACCOUNT_LOCKED`. Der Client zeigt eine entsprechende Meldung.

<!-- page nav -->

---

[‹ Cloud Saves](save-games.md) · [Inhalt](../README.md) · [Rollen und Rechte ›](roles-rights.md) · [English](../../en/administration/users.md)
