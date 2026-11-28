# /nodes/{node}/sdn

### GET `/nodes/{node}/sdn`

**SDN index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/sdn/zones`

**Get status for all zones.**

**Permissions:** Only list entries where you have 'SDN.Audit'

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/sdn/zones/{zone}`

****

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **zone** (`string`, format: `pve-sdn-zone-id`, required): The SDN zone object identifier.

**Returns:** `array`

---

### GET `/nodes/{node}/sdn/zones/{zone}/content`

**List zone content.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **zone** (`string`, format: `pve-sdn-zone-id`, required): The SDN zone object identifier.

**Returns:** `array`

---
