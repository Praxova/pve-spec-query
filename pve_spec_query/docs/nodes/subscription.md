# /nodes/{node}/subscription

### GET `/nodes/{node}/subscription`

**Read subscription info.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

---

### POST `/nodes/{node}/subscription`

**Update subscription info.**

**Parameters:**

- **force** (`boolean`, optional): Always connect to server, even if we have up to date info inside local cache.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

---

### PUT `/nodes/{node}/subscription`

**Set subscription key.**

**Parameters:**

- **key** (`string`, required): Proxmox VE subscription key
  - Pattern: `pve([1248])([cbsp])-[0-9a-f]{10}`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

---

### DELETE `/nodes/{node}/subscription`

**Delete subscription key of this node.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

---
