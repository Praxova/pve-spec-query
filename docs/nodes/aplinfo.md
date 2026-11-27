# /nodes/{node}/aplinfo

### GET `/nodes/{node}/aplinfo`

**Get list of appliances.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/aplinfo`

**Download appliance templates.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, required): The storage where the template will be stored
- **template** (`string`, required): The template which will downloaded

**Returns:** `string`

---
