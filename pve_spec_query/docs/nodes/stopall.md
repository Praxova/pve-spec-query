# /nodes/{node}/stopall

### POST `/nodes/{node}/stopall`

**Stop all VMs and Containers.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vms** (`string`, format: `pve-vmid-list`, optional): Only consider Guests with these IDs.

**Returns:** `string`

---
