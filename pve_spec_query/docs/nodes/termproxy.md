# /nodes/{node}/termproxy

### POST `/nodes/{node}/termproxy`

**Creates a VNC Shell proxy.**

**Permissions:** Restricted to users on realm 'pam'

**Parameters:**

- **cmd** (`string`, optional): Run specific command or default to login.
  - Default: `login`; Values: `login`, `upgrade`, `ceph_install`
- **cmd-opts** (`string`, optional): Add parameters to a command. Encoded as null terminated strings.
  - Default: ``
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **upgrade** (`boolean`, optional): Deprecated, use the 'cmd' property instead! Run 'apt-get dist-upgrade' instead of normal shell.
  - Default: `0`

**Returns:** `object`

- **port** (`integer`, required): No description
- **ticket** (`string`, required): No description
- **upid** (`string`, required): No description
- **user** (`string`, required): No description

---
