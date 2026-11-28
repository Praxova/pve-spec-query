# /nodes/{node}/cpu

### GET `/nodes/{node}/cpu`

**List all custom and default CPU models.**

**Permissions:** Only returns custom models when the current user has Sys.Audit on /nodes.

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---
