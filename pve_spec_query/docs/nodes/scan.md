# /nodes/{node}/scan

### GET `/nodes/{node}/scan`

**Index of available scan methods**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/scan/zfs`

**Scan zfs pool list on local node.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/scan/nfs`

**Scan remote NFS server.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **server** (`string`, format: `pve-storage-server`, required): The server address (name or IP).

**Returns:** `array`

---

### GET `/nodes/{node}/scan/cifs`

**Scan remote CIFS server.**

**Parameters:**

- **domain** (`string`, optional): SMB domain (Workgroup).
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **password** (`string`, optional): User password.
- **server** (`string`, format: `pve-storage-server`, required): The server address (name or IP).
- **username** (`string`, optional): User name.

**Returns:** `array`

---

### GET `/nodes/{node}/scan/glusterfs`

**Scan remote GlusterFS server.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **server** (`string`, format: `pve-storage-server`, required): The server address (name or IP).

**Returns:** `array`

---

### GET `/nodes/{node}/scan/iscsi`

**Scan remote iSCSI server.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **portal** (`string`, format: `pve-storage-portal-dns`, required): The iSCSI portal (IP or DNS name with optional port).

**Returns:** `array`

---

### GET `/nodes/{node}/scan/lvm`

**List local LVM volume groups.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/scan/lvmthin`

**List local LVM Thin Pools.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vg** (`string`, required): No description
  - Pattern: `[a-zA-Z0-9\.\+\_][a-zA-Z0-9\.\+\_\-]+`

**Returns:** `array`

---

### GET `/nodes/{node}/scan/usb`

**List local USB devices.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---
