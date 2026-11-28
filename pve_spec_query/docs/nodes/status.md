# /nodes/{node}/status

### GET `/nodes/{node}/status`

**Read node status**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

---

### POST `/nodes/{node}/status`

**Reboot or shutdown a node.**

**Parameters:**

- **command** (`string`, required): Specify the command.
  - Values: `reboot`, `shutdown`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

---
