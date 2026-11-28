# /nodes/{node}/apt

### GET `/nodes/{node}/apt`

**Directory index for apt (Advanced Package Tool).**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/apt/update`

**List available updates.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/apt/update`

**This is used to resynchronize the package index files from their sources (apt-get update).**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **notify** (`boolean`, optional): Send notification mail about new packages (to email address specified for user 'root@pam').
  - Default: `0`
- **quiet** (`boolean`, optional): Only produces output suitable for logging, omitting progress indicators.
  - Default: `0`

**Returns:** `string`

---

### GET `/nodes/{node}/apt/changelog`

**Get package changelogs.**

**Parameters:**

- **name** (`string`, required): Package name.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **version** (`string`, optional): Package version.

**Returns:** `string`

---

### GET `/nodes/{node}/apt/versions`

**Get package information for important Proxmox packages.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---
