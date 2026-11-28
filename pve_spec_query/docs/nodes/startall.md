# /nodes/{node}/startall

### POST `/nodes/{node}/startall`

**Start all VMs and containers located on this node (by default only those with onboot=1).**

**Parameters:**

- **force** (`boolean`, optional): Issue start command even if virtual guest have 'onboot' not set or set to off.
  - Default: `off`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vms** (`string`, format: `pve-vmid-list`, optional): Only consider guests from this comma separated list of VMIDs.

**Returns:** `string`

---
