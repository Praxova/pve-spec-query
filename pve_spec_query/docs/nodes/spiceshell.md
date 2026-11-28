# /nodes/{node}/spiceshell

### POST `/nodes/{node}/spiceshell`

**Creates a SPICE shell.**

**Permissions:** Restricted to users on realm 'pam'

**Parameters:**

- **cmd** (`string`, optional): Run specific command or default to login.
  - Default: `login`; Values: `login`, `upgrade`, `ceph_install`
- **cmd-opts** (`string`, optional): Add parameters to a command. Encoded as null terminated strings.
  - Default: ``
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **proxy** (`string`, format: `address`, optional): SPICE proxy server. This can be used by the client to specify the proxy server. All nodes in a cluster runs 'spiceproxy', so it is up to the client to choose one. By default, we return the node where the VM is currently running. As reasonable setting is to use same node you use to connect to the API (This is window.location.hostname for the JS GUI).
- **upgrade** (`boolean`, optional): Deprecated, use the 'cmd' property instead! Run 'apt-get dist-upgrade' instead of normal shell.
  - Default: `0`

**Returns:** `object`

- **host** (`string`, required): No description
- **password** (`string`, required): No description
- **proxy** (`string`, required): No description
- **tls-port** (`integer`, required): No description
- **type** (`string`, required): No description

---
