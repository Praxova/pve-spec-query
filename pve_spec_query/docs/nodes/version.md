# /nodes/{node}/version

### GET `/nodes/{node}/version`

**API version details**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

- **release** (`string`, required): The current installed Proxmox VE Release
- **repoid** (`string`, required): The short git commit hash ID from which this version was build
- **version** (`string`, required): The current installed pve-manager package version

---
