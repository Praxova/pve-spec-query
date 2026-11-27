# /pools API

### GET `/pools`

**Pool index.**

**Permissions:** List all pools where you have Pool.Allocate or VM.Allocate permissions on /pool/<pool>.

**Returns:** `array`

---

### POST `/pools`

**Create new pool.**

**Parameters:**

- **comment** (`string`, optional): No description
- **poolid** (`string`, format: `pve-poolid`, required): No description

---

### GET `/pools/{poolid}`

**Get pool configuration.**

**Parameters:**

- **poolid** (`string`, format: `pve-poolid`, required): No description

**Returns:** `object`

- **comment** (`string`, optional): No description
- **members** (`array`, required): No description

---

### PUT `/pools/{poolid}`

**Update pool data.**

**Permissions:** You also need the right to modify permissions on any object you add/delete.

**Parameters:**

- **comment** (`string`, optional): No description
- **delete** (`boolean`, optional): Remove vms/storage (instead of adding it).
- **poolid** (`string`, format: `pve-poolid`, required): No description
- **storage** (`string`, format: `pve-storage-id-list`, optional): List of storage IDs.
- **vms** (`string`, format: `pve-vmid-list`, optional): List of virtual machines.

---

### DELETE `/pools/{poolid}`

**Delete pool.**

**Permissions:** You can only delete empty pools (no members).

**Parameters:**

- **poolid** (`string`, format: `pve-poolid`, required): No description

---
