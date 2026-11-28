# /nodes/{node}/vncshell

### POST `/nodes/{node}/vncshell`

**Creates a VNC Shell proxy.**

**Permissions:** Restricted to users on realm 'pam'

**Parameters:**

- **cmd** (`string`, optional): Run specific command or default to login.
  - Default: `login`; Values: `login`, `upgrade`, `ceph_install`
- **cmd-opts** (`string`, optional): Add parameters to a command. Encoded as null terminated strings.
  - Default: ``
- **height** (`integer`, optional): sets the height of the console in pixels.
  - Range: min=16 max=2160
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **upgrade** (`boolean`, optional): Deprecated, use the 'cmd' property instead! Run 'apt-get dist-upgrade' instead of normal shell.
  - Default: `0`
- **websocket** (`boolean`, optional): use websocket instead of standard vnc.
- **width** (`integer`, optional): sets the width of the console in pixels.
  - Range: min=16 max=4096

**Returns:** `object`

- **cert** (`string`, required): No description
- **port** (`integer`, required): No description
- **ticket** (`string`, required): No description
- **upid** (`string`, required): No description
- **user** (`string`, required): No description

---
