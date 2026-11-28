# /nodes/{node}/hardware

### GET `/nodes/{node}/hardware`

**Index of hardware types**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/hardware/pci`

**List local PCI devices.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pci-class-blacklist** (`string`, format: `string-list`, optional): A list of blacklisted PCI classes, which will not be returned. Following are filtered by default: Memory Controller (05), Bridge (06), Generic System Peripheral (08) and Processor (0b).
  - Default: `05;06;08;0b`
- **verbose** (`boolean`, optional): If disabled, does only print the PCI IDs. Otherwise, additional information like vendor and device will be returned.
  - Default: `1`

**Returns:** `array`

---

### GET `/nodes/{node}/hardware/pci/{pciid}`

**Index of available pci methods**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pciid** (`string`, required): No description
  - Pattern: `(?:[0-9a-fA-F]{4}:)?[0-9a-fA-F]{2}:[0-9a-fA-F]{2}\.[0-9a-fA-F]`

**Returns:** `array`

---

### GET `/nodes/{node}/hardware/pci/{pciid}/mdev`

**List mediated device types for given PCI device.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pciid** (`string`, required): The PCI ID to list the mdev types for.
  - Pattern: `(?:[0-9a-fA-F]{4}:)?[0-9a-fA-F]{2}:[0-9a-fA-F]{2}\.[0-9a-fA-F]`

**Returns:** `array`

---
