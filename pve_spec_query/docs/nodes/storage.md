# /nodes/{node}/storage

### GET `/nodes/{node}/storage`

**Get status for all datastores.**

**Permissions:** Only list entries where you have 'Datastore.Audit' or 'Datastore.AllocateSpace' permissions on '/storage/<storage>'

**Parameters:**

- **content** (`string`, format: `pve-storage-content-list`, optional): Only list stores which support this content type.
- **enabled** (`boolean`, optional): Only list stores which are enabled (not disabled in config).
  - Default: `0`
- **format** (`boolean`, optional): Include information about formats
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, optional): Only list status for  specified storage
- **target** (`string`, format: `pve-node`, optional): If target is different to 'node', we only lists shared storages which content is accessible on this 'node' and the specified 'target' node.

**Returns:** `array`

---

### GET `/nodes/{node}/storage/{storage}`

****

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.

**Returns:** `array`

---

### GET `/nodes/{node}/storage/{storage}/prunebackups`

**Get prune information for backups. NOTE: this is only a preview and might not be what a subsequent prune call does if backups are removed/added in the meantime.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **prune-backups** (`string`, format: `prune-backups`, optional): Use these retention options instead of those from the storage configuration.
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **type** (`string`, optional): Either 'qemu' or 'lxc'. Only consider backups for guests of this type.
  - Values: `qemu`, `lxc`
- **vmid** (`integer`, format: `pve-vmid`, optional): Only consider backups for this guest.
  - Range: min=1

**Returns:** `array`

---

### DELETE `/nodes/{node}/storage/{storage}/prunebackups`

**Prune backups. Only those using the standard naming scheme are considered.**

**Permissions:** You need the 'Datastore.Allocate' privilege on the storage (or if a VM ID is specified, 'Datastore.AllocateSpace' and 'VM.Backup' for the VM).

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **prune-backups** (`string`, format: `prune-backups`, optional): Use these retention options instead of those from the storage configuration.
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **type** (`string`, optional): Either 'qemu' or 'lxc'. Only consider backups for guests of this type.
  - Values: `qemu`, `lxc`
- **vmid** (`integer`, format: `pve-vmid`, optional): Only prune backups for this VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/storage/{storage}/content`

**List storage content.**

**Parameters:**

- **content** (`string`, format: `pve-storage-content`, optional): Only list content of this type.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **vmid** (`integer`, format: `pve-vmid`, optional): Only list images for this VM
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/storage/{storage}/content`

**Allocate disk images.**

**Parameters:**

- **filename** (`string`, required): The name of the file to create.
- **format** (`string`, optional): No description
  - Values: `raw`, `qcow2`, `subvol`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **size** (`string`, required): Size in kilobyte (1024 bytes). Optional suffixes 'M' (megabyte, 1024K) and 'G' (gigabyte, 1024M)
  - Pattern: `\d+[MG]?`
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **vmid** (`integer`, format: `pve-vmid`, required): Specify owner VM
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/storage/{storage}/content/{volume}`

**Get volume attributes**

**Permissions:** You need read access for the volume.

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, optional): The storage identifier.
- **volume** (`string`, required): Volume identifier

**Returns:** `object`

- **format** (`string`, required): Format identifier ('raw', 'qcow2', 'subvol', 'iso', 'tgz' ...)
- **notes** (`string`, optional): Optional notes.
- **path** (`string`, required): The Path
- **size** (`integer`, required): Volume size in bytes.
- **used** (`integer`, required): Used space. Please note that most storage plugins do not report anything useful here.

---

### POST `/nodes/{node}/storage/{storage}/content/{volume}`

**Copy a volume. This is experimental code - do not use.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, optional): The storage identifier.
- **target** (`string`, required): Target volume identifier
- **target_node** (`string`, format: `pve-node`, optional): Target node. Default is local node.
- **volume** (`string`, required): Source volume identifier

**Returns:** `string`

---

### PUT `/nodes/{node}/storage/{storage}/content/{volume}`

**Update volume attributes**

**Permissions:** You need read access for the volume.

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **notes** (`string`, optional): The new notes.
- **storage** (`string`, format: `pve-storage-id`, optional): The storage identifier.
- **volume** (`string`, required): Volume identifier

---

### DELETE `/nodes/{node}/storage/{storage}/content/{volume}`

**Delete volume**

**Permissions:** You need 'Datastore.Allocate' privilege on the storage (or 'Datastore.AllocateSpace' for backup volumes if you have VM.Backup privilege on the VM).

**Parameters:**

- **delay** (`integer`, optional): Time to wait for the task to finish. We return 'null' if the task finish within that time.
  - Range: min=1 max=30
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, optional): The storage identifier.
- **volume** (`string`, required): Volume identifier

**Returns:** `string`

---

### GET `/nodes/{node}/storage/{storage}/status`

**Read storage status.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.

**Returns:** `object`

---

### GET `/nodes/{node}/storage/{storage}/rrd`

**Read storage RRD statistics (returns PNG).**

**Parameters:**

- **cf** (`string`, optional): The RRD consolidation function
  - Values: `AVERAGE`, `MAX`
- **ds** (`string`, format: `pve-configid-list`, required): The list of datasources you want to display.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **timeframe** (`string`, required): Specify the time frame you are interested in.
  - Values: `hour`, `day`, `week`, `month`, `year`

**Returns:** `object`

- **filename** (`string`, required): No description

---

### GET `/nodes/{node}/storage/{storage}/rrddata`

**Read storage RRD statistics.**

**Parameters:**

- **cf** (`string`, optional): The RRD consolidation function
  - Values: `AVERAGE`, `MAX`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **timeframe** (`string`, required): Specify the time frame you are interested in.
  - Values: `hour`, `day`, `week`, `month`, `year`

**Returns:** `array`

---

### POST `/nodes/{node}/storage/{storage}/upload`

**Upload templates and ISO images.**

**Parameters:**

- **content** (`string`, format: `pve-storage-content`, required): Content type.
- **filename** (`string`, required): The name of the file to create.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **tmpfilename** (`string`, optional): The source file name. This parameter is usually set by the REST handler. You can only overwrite it when connecting to the trusted port on localhost.

**Returns:** `string`

---
