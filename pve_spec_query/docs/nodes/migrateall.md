# /nodes/{node}/migrateall

### POST `/nodes/{node}/migrateall`

**Migrate all VMs and Containers.**

**Parameters:**

- **maxworkers** (`integer`, optional): Maximal number of parallel migration job. If not set use 'max_workers' from datacenter.cfg, one of both must be set!
  - Range: min=1
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **target** (`string`, format: `pve-node`, required): Target node.
- **vms** (`string`, format: `pve-vmid-list`, optional): Only consider Guests with these IDs.
- **with-local-disks** (`boolean`, optional): Enable live storage migration for local disk

**Returns:** `string`

---
