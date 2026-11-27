# /access API

### GET `/access`

**Directory index.**

**Returns:** `array`

---

### GET `/access/users`

**User index.**

**Permissions:** The returned list is restricted to users where you have 'User.Modify' or 'Sys.Audit' permissions on '/access/groups' or on a group the user belongs too. But it always includes the current (authenticated) user.

**Parameters:**

- **enabled** (`boolean`, optional): Optional filter for enable property.
- **full** (`boolean`, optional): Include group and token information.
  - Default: `0`

**Returns:** `array`

---

### POST `/access/users`

**Create new user.**

**Permissions:** You need 'Realm.AllocateUser' on '/access/realm/<realm>' on the realm of user <userid>, and 'User.Modify' permissions to '/access/groups/<group>' for any group specified (or 'User.Modify' on '/access/groups' if you pass no groups.

**Parameters:**

- **comment** (`string`, optional): No description
- **email** (`string`, format: `email-opt`, optional): No description
- **enable** (`boolean`, optional): Enable the account (default). You can set this to '0' to disable the account
  - Default: `1`
- **expire** (`integer`, optional): Account expiration date (seconds since epoch). '0' means no expiration date.
  - Range: min=0
- **firstname** (`string`, optional): No description
- **groups** (`string`, format: `pve-groupid-list`, optional): No description
- **keys** (`string`, optional): Keys for two factor auth (yubico).
- **lastname** (`string`, optional): No description
- **password** (`string`, optional): Initial password.
- **userid** (`string`, format: `pve-userid`, required): User ID

---

### GET `/access/users/{userid}`

**Get user configuration.**

**Parameters:**

- **userid** (`string`, format: `pve-userid`, required): User ID

**Returns:** `object`

- **comment** (`string`, optional): No description
- **email** (`string`, format: `email-opt`, optional): No description
- **enable** (`boolean`, optional): Enable the account (default). You can set this to '0' to disable the account
  - Default: `1`
- **expire** (`integer`, optional): Account expiration date (seconds since epoch). '0' means no expiration date.
  - Range: min=0
- **firstname** (`string`, optional): No description
- **groups** (`array`, optional): No description
- **keys** (`string`, optional): Keys for two factor auth (yubico).
- **lastname** (`string`, optional): No description
- **tokens** (`object`, optional): No description

---

### PUT `/access/users/{userid}`

**Update user configuration.**

**Parameters:**

- **append** (`boolean`, optional): No description
- **comment** (`string`, optional): No description
- **email** (`string`, format: `email-opt`, optional): No description
- **enable** (`boolean`, optional): Enable the account (default). You can set this to '0' to disable the account
  - Default: `1`
- **expire** (`integer`, optional): Account expiration date (seconds since epoch). '0' means no expiration date.
  - Range: min=0
- **firstname** (`string`, optional): No description
- **groups** (`string`, format: `pve-groupid-list`, optional): No description
- **keys** (`string`, optional): Keys for two factor auth (yubico).
- **lastname** (`string`, optional): No description
- **userid** (`string`, format: `pve-userid`, required): User ID

---

### DELETE `/access/users/{userid}`

**Delete user.**

**Parameters:**

- **userid** (`string`, format: `pve-userid`, required): User ID

---

### GET `/access/users/{userid}/tfa`

**Get user TFA types (Personal and Realm).**

**Parameters:**

- **userid** (`string`, format: `pve-userid`, required): User ID

**Returns:** `object`

- **realm** (`string`, optional): The type of TFA the users realm has set, if any.
  - Values: `oath`, `yubico`
- **user** (`string`, optional): The type of TFA the user has set, if any.
  - Values: `oath`, `u2f`

---

### GET `/access/users/{userid}/token`

**Get user API tokens.**

**Parameters:**

- **userid** (`string`, format: `pve-userid`, required): User ID

**Returns:** `array`

---

### GET `/access/users/{userid}/token/{tokenid}`

**Get specific API token information.**

**Parameters:**

- **tokenid** (`string`, required): User-specific token identifier.
  - Pattern: `(?^:[A-Za-z][A-Za-z0-9\.\-_]+)`
- **userid** (`string`, format: `pve-userid`, required): User ID

**Returns:** `object`

- **comment** (`string`, optional): No description
- **expire** (`integer`, optional): API token expiration date (seconds since epoch). '0' means no expiration date.
  - Default: `same as user`; Range: min=0
- **privsep** (`boolean`, optional): Restrict API token privileges with separate ACLs (default), or give full privileges of corresponding user.
  - Default: `1`

---

### POST `/access/users/{userid}/token/{tokenid}`

**Generate a new API token for a specific user. NOTE: returns API token value, which needs to be stored as it cannot be retrieved afterwards!**

**Parameters:**

- **comment** (`string`, optional): No description
- **expire** (`integer`, optional): API token expiration date (seconds since epoch). '0' means no expiration date.
  - Default: `same as user`; Range: min=0
- **privsep** (`boolean`, optional): Restrict API token privileges with separate ACLs (default), or give full privileges of corresponding user.
  - Default: `1`
- **tokenid** (`string`, required): User-specific token identifier.
  - Pattern: `(?^:[A-Za-z][A-Za-z0-9\.\-_]+)`
- **userid** (`string`, format: `pve-userid`, required): User ID

**Returns:** `object`

- **full-tokenid** (`string`, required): The full token id.
- **info** (`object`, required): No description
- **value** (`string`, required): API token value used for authentication.

---

### PUT `/access/users/{userid}/token/{tokenid}`

**Update API token for a specific user.**

**Parameters:**

- **comment** (`string`, optional): No description
- **expire** (`integer`, optional): API token expiration date (seconds since epoch). '0' means no expiration date.
  - Default: `same as user`; Range: min=0
- **privsep** (`boolean`, optional): Restrict API token privileges with separate ACLs (default), or give full privileges of corresponding user.
  - Default: `1`
- **tokenid** (`string`, required): User-specific token identifier.
  - Pattern: `(?^:[A-Za-z][A-Za-z0-9\.\-_]+)`
- **userid** (`string`, format: `pve-userid`, required): User ID

**Returns:** `object`

- **comment** (`string`, optional): No description
- **expire** (`integer`, optional): API token expiration date (seconds since epoch). '0' means no expiration date.
  - Default: `same as user`; Range: min=0
- **privsep** (`boolean`, optional): Restrict API token privileges with separate ACLs (default), or give full privileges of corresponding user.
  - Default: `1`

---

### DELETE `/access/users/{userid}/token/{tokenid}`

**Remove API token for a specific user.**

**Parameters:**

- **tokenid** (`string`, required): User-specific token identifier.
  - Pattern: `(?^:[A-Za-z][A-Za-z0-9\.\-_]+)`
- **userid** (`string`, format: `pve-userid`, required): User ID

---

### GET `/access/groups`

**Group index.**

**Permissions:** The returned list is restricted to groups where you have 'User.Modify', 'Sys.Audit'  or 'Group.Allocate' permissions on /access/groups/<group>.

**Returns:** `array`

---

### POST `/access/groups`

**Create new group.**

**Parameters:**

- **comment** (`string`, optional): No description
- **groupid** (`string`, format: `pve-groupid`, required): No description

---

### GET `/access/groups/{groupid}`

**Get group configuration.**

**Parameters:**

- **groupid** (`string`, format: `pve-groupid`, required): No description

**Returns:** `object`

- **comment** (`string`, optional): No description
- **members** (`array`, required): No description

---

### PUT `/access/groups/{groupid}`

**Update group data.**

**Parameters:**

- **comment** (`string`, optional): No description
- **groupid** (`string`, format: `pve-groupid`, required): No description

---

### DELETE `/access/groups/{groupid}`

**Delete group.**

**Parameters:**

- **groupid** (`string`, format: `pve-groupid`, required): No description

---

### GET `/access/roles`

**Role index.**

**Returns:** `array`

---

### POST `/access/roles`

**Create new role.**

**Parameters:**

- **privs** (`string`, format: `pve-priv-list`, optional): No description
- **roleid** (`string`, format: `pve-roleid`, required): No description

---

### GET `/access/roles/{roleid}`

**Get role configuration.**

**Parameters:**

- **roleid** (`string`, format: `pve-roleid`, required): No description

**Returns:** `object`

- **Datastore.Allocate** (`boolean`, optional): No description
- **Datastore.AllocateSpace** (`boolean`, optional): No description
- **Datastore.AllocateTemplate** (`boolean`, optional): No description
- **Datastore.Audit** (`boolean`, optional): No description
- **Group.Allocate** (`boolean`, optional): No description
- **Permissions.Modify** (`boolean`, optional): No description
- **Pool.Allocate** (`boolean`, optional): No description
- **Realm.Allocate** (`boolean`, optional): No description
- **Realm.AllocateUser** (`boolean`, optional): No description
- **SDN.Allocate** (`boolean`, optional): No description
- **SDN.Audit** (`boolean`, optional): No description
- **Sys.Audit** (`boolean`, optional): No description
- **Sys.Console** (`boolean`, optional): No description
- **Sys.Modify** (`boolean`, optional): No description
- **Sys.PowerMgmt** (`boolean`, optional): No description
- **Sys.Syslog** (`boolean`, optional): No description
- **User.Modify** (`boolean`, optional): No description
- **VM.Allocate** (`boolean`, optional): No description
- **VM.Audit** (`boolean`, optional): No description
- **VM.Backup** (`boolean`, optional): No description
- **VM.Clone** (`boolean`, optional): No description
- **VM.Config.CDROM** (`boolean`, optional): No description
- **VM.Config.CPU** (`boolean`, optional): No description
- **VM.Config.Cloudinit** (`boolean`, optional): No description
- **VM.Config.Disk** (`boolean`, optional): No description
- **VM.Config.HWType** (`boolean`, optional): No description
- **VM.Config.Memory** (`boolean`, optional): No description
- **VM.Config.Network** (`boolean`, optional): No description
- **VM.Config.Options** (`boolean`, optional): No description
- **VM.Console** (`boolean`, optional): No description
- **VM.Migrate** (`boolean`, optional): No description
- **VM.Monitor** (`boolean`, optional): No description
- **VM.PowerMgmt** (`boolean`, optional): No description
- **VM.Snapshot** (`boolean`, optional): No description
- **VM.Snapshot.Rollback** (`boolean`, optional): No description

---

### PUT `/access/roles/{roleid}`

**Update an existing role.**

**Parameters:**

- **append** (`boolean`, optional): No description
- **privs** (`string`, format: `pve-priv-list`, optional): No description
- **roleid** (`string`, format: `pve-roleid`, required): No description

---

### DELETE `/access/roles/{roleid}`

**Delete role.**

**Parameters:**

- **roleid** (`string`, format: `pve-roleid`, required): No description

---

### GET `/access/acl`

**Get Access Control List (ACLs).**

**Permissions:** The returned list is restricted to objects where you have rights to modify permissions.

**Returns:** `array`

---

### PUT `/access/acl`

**Update Access Control List (add or remove permissions).**

**Parameters:**

- **delete** (`boolean`, optional): Remove permissions (instead of adding it).
- **groups** (`string`, format: `pve-groupid-list`, optional): List of groups.
- **path** (`string`, required): Access control path
- **propagate** (`boolean`, optional): Allow to propagate (inherit) permissions.
  - Default: `1`
- **roles** (`string`, format: `pve-roleid-list`, required): List of roles.
- **tokens** (`string`, format: `pve-tokenid-list`, optional): List of API tokens.
- **users** (`string`, format: `pve-userid-list`, optional): List of users.

---

### GET `/access/domains`

**Authentication domain index.**

**Permissions:** Anyone can access that, because we need that list for the login box (before the user is authenticated).

**Returns:** `array`

---

### POST `/access/domains`

**Add an authentication server.**

**Parameters:**

- **base_dn** (`string`, optional): LDAP base domain name
  - Pattern: `\w+=[^,]+(,\s*\w+=[^,]+)*`
- **bind_dn** (`string`, optional): LDAP bind domain name
  - Pattern: `\w+=[^,]+(,\s*\w+=[^,]+)*`
- **capath** (`string`, optional): Path to the CA certificate store
  - Default: `/etc/ssl/certs`
- **case-sensitive** (`boolean`, optional): username is case-sensitive
  - Default: `1`
- **cert** (`string`, optional): Path to the client certificate
- **certkey** (`string`, optional): Path to the client certificate key
- **comment** (`string`, optional): Description.
- **default** (`boolean`, optional): Use this as default realm
- **domain** (`string`, optional): AD domain name
  - Pattern: `\S+`
- **filter** (`string`, optional): LDAP filter for user sync.
- **group_classes** (`string`, format: `ldap-simple-attr-list`, optional): The objectclasses for groups.
  - Default: `groupOfNames, group, univentionGroup, ipausergroup`
- **group_dn** (`string`, optional): LDAP base domain name for group sync. If not set, the base_dn will be used.
  - Pattern: `\w+=[^,]+(,\s*\w+=[^,]+)*`
- **group_filter** (`string`, optional): LDAP filter for group sync.
- **group_name_attr** (`string`, format: `ldap-simple-attr`, optional): LDAP attribute representing a groups name. If not set or found, the first value of the DN will be used as name.
- **mode** (`string`, optional): LDAP protocol mode.
  - Default: `ldap`; Values: `ldap`, `ldaps`, `ldap+starttls`
- **password** (`string`, optional): LDAP bind password. Will be stored in '/etc/pve/priv/realm/<REALM>.pw'.
- **port** (`integer`, optional): Server port.
  - Range: min=1 max=65535
- **realm** (`string`, format: `pve-realm`, required): Authentication domain ID
- **secure** (`boolean`, optional): Use secure LDAPS protocol. DEPRECATED: use 'mode' instead.
- **server1** (`string`, format: `address`, optional): Server IP address (or DNS name)
- **server2** (`string`, format: `address`, optional): Fallback Server IP address (or DNS name)
- **sslversion** (`string`, optional): LDAPS TLS/SSL version. It's not recommended to use version older than 1.2!
  - Values: `tlsv1`, `tlsv1_1`, `tlsv1_2`, `tlsv1_3`
- **sync-defaults-options** (`string`, format: `realm-sync-options`, optional): The default options for behavior of synchronizations.
- **sync_attributes** (`string`, optional): Comma separated list of key=value pairs for specifying which LDAP attributes map to which PVE user field. For example, to map the LDAP attribute 'mail' to PVEs 'email', write  'email=mail'. By default, each PVE user field is represented  by an LDAP attribute of the same name.
  - Pattern: `\w+=[^,]+(,\s*\w+=[^,]+)*`
- **tfa** (`string`, format: `pve-tfa-config`, optional): Use Two-factor authentication.
- **type** (`string`, required): Realm type.
  - Values: `ad`, `ldap`, `pam`, `pve`
- **user_attr** (`string`, optional): LDAP user attribute name
  - Pattern: `\S{2,}`
- **user_classes** (`string`, format: `ldap-simple-attr-list`, optional): The objectclasses for users.
  - Default: `inetorgperson, posixaccount, person, user`
- **verify** (`boolean`, optional): Verify the server's SSL certificate
  - Default: `0`

---

### GET `/access/domains/{realm}`

**Get auth server configuration.**

**Parameters:**

- **realm** (`string`, format: `pve-realm`, required): Authentication domain ID

---

### PUT `/access/domains/{realm}`

**Update authentication server settings.**

**Parameters:**

- **base_dn** (`string`, optional): LDAP base domain name
  - Pattern: `\w+=[^,]+(,\s*\w+=[^,]+)*`
- **bind_dn** (`string`, optional): LDAP bind domain name
  - Pattern: `\w+=[^,]+(,\s*\w+=[^,]+)*`
- **capath** (`string`, optional): Path to the CA certificate store
  - Default: `/etc/ssl/certs`
- **case-sensitive** (`boolean`, optional): username is case-sensitive
  - Default: `1`
- **cert** (`string`, optional): Path to the client certificate
- **certkey** (`string`, optional): Path to the client certificate key
- **comment** (`string`, optional): Description.
- **default** (`boolean`, optional): Use this as default realm
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **domain** (`string`, optional): AD domain name
  - Pattern: `\S+`
- **filter** (`string`, optional): LDAP filter for user sync.
- **group_classes** (`string`, format: `ldap-simple-attr-list`, optional): The objectclasses for groups.
  - Default: `groupOfNames, group, univentionGroup, ipausergroup`
- **group_dn** (`string`, optional): LDAP base domain name for group sync. If not set, the base_dn will be used.
  - Pattern: `\w+=[^,]+(,\s*\w+=[^,]+)*`
- **group_filter** (`string`, optional): LDAP filter for group sync.
- **group_name_attr** (`string`, format: `ldap-simple-attr`, optional): LDAP attribute representing a groups name. If not set or found, the first value of the DN will be used as name.
- **mode** (`string`, optional): LDAP protocol mode.
  - Default: `ldap`; Values: `ldap`, `ldaps`, `ldap+starttls`
- **password** (`string`, optional): LDAP bind password. Will be stored in '/etc/pve/priv/realm/<REALM>.pw'.
- **port** (`integer`, optional): Server port.
  - Range: min=1 max=65535
- **realm** (`string`, format: `pve-realm`, required): Authentication domain ID
- **secure** (`boolean`, optional): Use secure LDAPS protocol. DEPRECATED: use 'mode' instead.
- **server1** (`string`, format: `address`, optional): Server IP address (or DNS name)
- **server2** (`string`, format: `address`, optional): Fallback Server IP address (or DNS name)
- **sslversion** (`string`, optional): LDAPS TLS/SSL version. It's not recommended to use version older than 1.2!
  - Values: `tlsv1`, `tlsv1_1`, `tlsv1_2`, `tlsv1_3`
- **sync-defaults-options** (`string`, format: `realm-sync-options`, optional): The default options for behavior of synchronizations.
- **sync_attributes** (`string`, optional): Comma separated list of key=value pairs for specifying which LDAP attributes map to which PVE user field. For example, to map the LDAP attribute 'mail' to PVEs 'email', write  'email=mail'. By default, each PVE user field is represented  by an LDAP attribute of the same name.
  - Pattern: `\w+=[^,]+(,\s*\w+=[^,]+)*`
- **tfa** (`string`, format: `pve-tfa-config`, optional): Use Two-factor authentication.
- **user_attr** (`string`, optional): LDAP user attribute name
  - Pattern: `\S{2,}`
- **user_classes** (`string`, format: `ldap-simple-attr-list`, optional): The objectclasses for users.
  - Default: `inetorgperson, posixaccount, person, user`
- **verify** (`boolean`, optional): Verify the server's SSL certificate
  - Default: `0`

---

### DELETE `/access/domains/{realm}`

**Delete an authentication server.**

**Parameters:**

- **realm** (`string`, format: `pve-realm`, required): Authentication domain ID

---

### POST `/access/domains/{realm}/sync`

**Syncs users and/or groups from the configured LDAP to user.cfg. NOTE: Synced groups will have the name 'name-$realm', so make sure those groups do not exist to prevent overwriting.**

**Permissions:** 'Realm.AllocateUser' on '/access/realm/<realm>' and  'User.Modify' permissions to '/access/groups/'.

**Parameters:**

- **dry-run** (`boolean`, optional): If set, does not write anything.
  - Default: `0`
- **enable-new** (`boolean`, optional): Enable newly synced users immediately.
  - Default: `1`
- **full** (`boolean`, optional): If set, uses the LDAP Directory as source of truth, deleting users or groups not returned from the sync. Otherwise only syncs information which is not already present, and does not deletes or modifies anything else.
- **purge** (`boolean`, optional): Remove ACLs for users or groups which were removed from the config during a sync.
- **realm** (`string`, format: `pve-realm`, required): Authentication domain ID
- **scope** (`string`, optional): Select what to sync.
  - Values: `users`, `groups`, `both`

**Returns:** `string`

---

### GET `/access/ticket`

**Dummy. Useful for formatters which want to provide a login page.**

---

### POST `/access/ticket`

**Create or verify authentication ticket.**

**Permissions:** You need to pass valid credientials.

**Parameters:**

- **otp** (`string`, optional): One-time password for Two-factor authentication.
- **password** (`string`, required): The secret password. This can also be a valid ticket.
- **path** (`string`, optional): Verify ticket, and check if user have access 'privs' on 'path'
- **privs** (`string`, format: `pve-priv-list`, optional): Verify ticket, and check if user have access 'privs' on 'path'
- **realm** (`string`, format: `pve-realm`, optional): You can optionally pass the realm using this parameter. Normally the realm is simply added to the username <username>@<relam>.
- **username** (`string`, required): User name

**Returns:** `object`

- **CSRFPreventionToken** (`string`, optional): No description
- **clustername** (`string`, optional): No description
- **ticket** (`string`, optional): No description
- **username** (`string`, required): No description

---

### PUT `/access/password`

**Change user password.**

**Permissions:** Each user is allowed to change his own password. A user can change the password of another user if he has 'Realm.AllocateUser' (on the realm of user <userid>) and 'User.Modify' permission on /access/groups/<group> on a group where user <userid> is member of.

**Parameters:**

- **password** (`string`, required): The new password.
- **userid** (`string`, format: `pve-userid`, required): User ID

---

### POST `/access/tfa`

**Finish a u2f challenge.**

**Parameters:**

- **response** (`string`, required): The response to the current authentication challenge.

**Returns:** `object`

- **ticket** (`string`, required): No description

---

### PUT `/access/tfa`

**Change user u2f authentication.**

**Permissions:** A user can change their own u2f or totp token.

**Parameters:**

- **action** (`string`, required): The action to perform
  - Values: `delete`, `new`, `confirm`
- **config** (`string`, format: `pve-tfa-config`, optional): A TFA configuration. This must currently be of type TOTP of not set at all.
- **key** (`string`, format: `pve-tfa-secret`, optional): When adding TOTP, the shared secret value.
- **password** (`string`, optional): The current password.
- **response** (`string`, optional): Either the the response to the current u2f registration challenge, or, when adding TOTP, the currently valid TOTP value.
- **userid** (`string`, format: `pve-userid`, required): User ID

**Returns:** `object`

---

### GET `/access/permissions`

**Retrieve effective permissions of given user/token.**

**Permissions:** Each user/token is allowed to dump their own permissions. A user can dump the permissions of another user if they have 'Sys.Audit' permission on /access.

**Parameters:**

- **path** (`string`, optional): Only dump this specific path, not the whole tree.
- **userid** (`string`, optional): User ID or full API token ID
  - Pattern: `(?^:^(?^:[^\s:/]+)\@(?^:[A-Za-z][A-Za-z0-9\.\-_]+)(?:!(?^:[A-Za-z][A-Za-z0-9\.\-_]+))?$)`

**Returns:** `object`

---
