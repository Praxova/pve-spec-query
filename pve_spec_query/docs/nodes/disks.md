# /nodes/{node}/disks

### GET `/nodes/{node}/disks`

**Node index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/disks/lvm`

**List LVM Volume Groups**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

- **children** (`array`, required): No description
- **leaf** (`boolean`, required): No description

---

### POST `/nodes/{node}/disks/lvm`

**Create an LVM Volume Group**

**Parameters:**

- **add_storage** (`boolean`, optional): Configure storage using the Volume Group
  - Default: `0`
- **device** (`string`, required): The block device you want to create the volume group on
- **name** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### GET `/nodes/{node}/disks/lvmthin`

**List LVM thinpools**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/disks/lvmthin`

**Create an LVM thinpool**

**Parameters:**

- **add_storage** (`boolean`, optional): Configure storage using the thinpool.
  - Default: `0`
- **device** (`string`, required): The block device you want to create the thinpool on.
- **name** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### GET `/nodes/{node}/disks/directory`

**PVE Managed Directory storages.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/disks/directory`

**Create a Filesystem on an unused disk. Will be mounted under '/mnt/pve/NAME'.**

**Parameters:**

- **add_storage** (`boolean`, optional): Configure storage using the directory.
  - Default: `0`
- **device** (`string`, required): The block device you want to create the filesystem on.
- **filesystem** (`string`, optional): The desired filesystem.
  - Default: `ext4`; Values: `ext4`, `xfs`
- **name** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### GET `/nodes/{node}/disks/zfs`

**List Zpools.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/disks/zfs`

**Create a ZFS pool.**

**Parameters:**

- **add_storage** (`boolean`, optional): Configure storage using the zpool.
  - Default: `0`
- **ashift** (`integer`, optional): Pool sector size exponent.
  - Default: `12`; Range: min=9 max=16
- **compression** (`string`, optional): The compression algorithm to use.
  - Default: `on`; Values: `on`, `off`, `gzip`, `lz4`, `lzjb`, `zle`
- **devices** (`string`, format: `string-list`, required): The block devices you want to create the zpool on.
- **name** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **raidlevel** (`string`, required): The RAID level to use.
  - Values: `single`, `mirror`, `raid10`, `raidz`, `raidz2`, `raidz3`

**Returns:** `string`

---

### GET `/nodes/{node}/disks/zfs/{name}`

**Get details about a zpool.**

**Parameters:**

- **name** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

- **action** (`string`, optional): Information about the recommended action to fix the state.
- **children** (`array`, required): The pool configuration information, including the vdevs for each section (e.g. spares, cache), may be nested.
- **errors** (`string`, required): Information about the errors on the zpool.
- **name** (`string`, required): The name of the zpool.
- **scan** (`string`, required): Information about the last/current scrub.
- **state** (`string`, required): The state of the zpool.
- **status** (`string`, optional): Information about the state of the zpool.

---

### GET `/nodes/{node}/disks/list`

**List local disks.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skipsmart** (`boolean`, optional): Skip smart checks.
  - Default: `0`
- **type** (`string`, optional): Only list specific types of disks.
  - Values: `unused`, `journal_disks`

**Returns:** `array`

---

### GET `/nodes/{node}/disks/smart`

**Get SMART Health of a disk.**

**Parameters:**

- **disk** (`string`, required): Block device name
  - Pattern: `^/dev/[a-zA-Z0-9\/]+$`
- **healthonly** (`boolean`, optional): If true returns only the health status
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

- **attributes** (`array`, optional): No description
- **health** (`string`, required): No description
- **text** (`string`, optional): No description
- **type** (`string`, optional): No description

---

### POST `/nodes/{node}/disks/initgpt`

**Initialize Disk with GPT**

**Parameters:**

- **disk** (`string`, required): Block device name
  - Pattern: `^/dev/[a-zA-Z0-9\/]+$`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **uuid** (`string`, optional): UUID for the GPT table
  - Pattern: `[a-fA-F0-9\-]+`

**Returns:** `string`

---
