# Single Sign On

Fream supports login through OpenID Connect providers. Providers are managed in the admin panel under **Settings** and require the right `admin.sso.manage`.

## How a login works

1. The login screen lists the enabled providers with name and banner.
2. The user picks one. The browser opens the login page of the provider.
3. After the login the provider sends the browser back to Fream with a code.
4. The server exchanges the code for tokens, checks the signature of the ID token and reads the user info.
5. The server finds the Fream account linked to this provider and subject, or creates one.
6. Roles are synced from the group mappings. The user gets a Fream token like after a normal login.

The desktop client opens the system browser for steps 2 and 3 and polls the server until the login is done.

## Settings of a provider

| Field | Meaning |
|---|---|
| Name | Shown on the login button. |
| Enabled | Only enabled providers appear on the login screen. |
| OpenID endpoint | Base address of the provider. Fream reads `/.well-known/openid-configuration` from there. |
| Client id and secret | The client registration at the provider. |
| Additional scopes | Scopes besides `openid`, `profile` and `email`, for example one that adds the groups. |
| Role claim | Path of the claim that holds the groups, for example `groups` or `realm_access.roles`. A dot that is part of a name is written as `\.`. |
| Role mappings | Group of the provider to Fream role. Group names are compared ignoring case. |
| Allow new users | Creates a Fream account at the first login. If disabled, only already linked accounts can log in. |
| Assign default roles | New accounts also get the roles marked for new users. |
| Require mapped group | Only users with at least one mapped group may log in. |
| Banner | Image on the login button. |

### Advanced switches

These switches are meant for providers that deviate from the standard.

| Switch | Effect |
|---|---|
| Disable HTTPS discovery | Allows discovery over plain HTTP, for tests in a local network. |
| Disable pushed authorization | Does not use pushed authorization requests even if the provider offers them. |
| Do not validate endpoints | Accepts endpoints on another host than the configured address. |
| Do not validate issuer | Accepts an issuer name that differs from the address. |
| Do not load profile | Uses only the ID token, without the user info endpoint. |
| Scheme and port override | Rewrites the addresses from the discovery, for providers behind a proxy that report internal addresses. |

## Roles from groups

At every login the roles that came from this provider are set to exactly the mapped ones. Roles given by hand or by another provider stay. The last admin never loses the admin role through a sync. A wrong mapping can be corrected through an account with password login.

## Errors at the login

| Code | Meaning |
|---|---|
| `NEW_USERS_DISABLED` | The account does not exist yet and the provider does not allow new users. |
| `NO_MAPPED_GROUP` | The provider requires a mapped group and the user has none. |
| `ACCOUNT_LOCKED`, `NO_ROLE` | The Fream account is locked or has no role. |

SSO accounts cannot log in with a password. Quick Connect on other devices works.

## Redirect addresses

Register the following address as redirect URI at the provider, using the address of the Fream server.

- `https://fream.example.org/api/sso/client-callback` for the desktop client
Own integrations that finish the login with `POST /api/sso/callback/{providerId}` register their own redirect address.

<!-- page nav -->

---

[‹ Roles and rights](roles-rights.md) · [Contents](../README.md) · [Settings ›](settings.md) · [Deutsch](../../de/administration/sso.md)
