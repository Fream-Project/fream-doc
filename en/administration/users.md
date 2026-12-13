# Users and registration

## Account creation

| Method | Description |
|---|---|
| Registration in the client | With name and password, if `registration_enabled` is `true` |
| Admin panel | Created by an admin under **Users** |
| Single sign on | Created at the first login through a provider, if the provider allows new users, see [Single Sign On](sso.md) |

New accounts get all roles with the option **Assign to new users**. For SSO accounts the roles can come from group mappings instead.

## Disabling registration

With `registration_enabled` set to `false`, the client hides the registration and the server rejects `POST /api/auth/register` with `REGISTRATION_DISABLED`.

## User management

| Function | Description | Right |
|---|---|---|
| List | All users with their roles | `admin.users.view` |
| Create, rename, set password, delete | The last admin cannot be deleted. | `admin.users.manage` |
| Roles | Shown as chips, removed with the cross and added through a dialog. Roles from SSO cannot be removed here. | `admin.roles.manage` |
| Personal adjustments | Rights and limits for this user only, taking precedence over all roles | `admin.roles.manage` |
| Lock | A locked user cannot log in, open sessions end with the next request. | `moderation.users.lock` or `admin.roles.manage` |
| Effective rights | Every right with its origin | `admin.users.view` |

Users without the admin role only manage users whose highest role is below their own. See [Roles and rights](roles-rights.md).

## Devices

Every client has a device ID, and the server keeps track of the devices of each user. In the client they can be viewed and removed under **Settings > Devices**, optionally together with their per device saves.

## Locked accounts and accounts without a role

Users without a role or with the right `account.login` denied cannot log in. The login then answers with `NO_ROLE` or `ACCOUNT_LOCKED`. The client shows a corresponding message.

<!-- page nav -->

---

[‹ Cloud saves](save-games.md) · [Contents](../README.md) · [Roles and rights ›](roles-rights.md) · [Deutsch](../../de/administration/users.md)
