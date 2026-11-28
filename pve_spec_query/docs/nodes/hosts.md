# /nodes/{node}/hosts

### GET `/nodes/{node}/hosts`

**Get the content of /etc/hosts.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

- **data** (`string`, required): The content of /etc/hosts.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.

---

### POST `/nodes/{node}/hosts`

**Write /etc/hosts.**

**Parameters:**

- **data** (`string`, required): The target content of /etc/hosts.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **node** (`string`, format: `pve-node`, required): The cluster node name.

---
