# /nodes/{node}/dns

### GET `/nodes/{node}/dns`

**Read DNS settings.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

- **dns1** (`string`, optional): First name server IP address.
- **dns2** (`string`, optional): Second name server IP address.
- **dns3** (`string`, optional): Third name server IP address.
- **search** (`string`, optional): Search domain for host-name lookup.

---

### PUT `/nodes/{node}/dns`

**Write DNS settings.**

**Parameters:**

- **dns1** (`string`, format: `ip`, optional): First name server IP address.
- **dns2** (`string`, format: `ip`, optional): Second name server IP address.
- **dns3** (`string`, format: `ip`, optional): Third name server IP address.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **search** (`string`, required): Search domain for host-name lookup.

---
