# /nodes/{node}/time

### GET `/nodes/{node}/time`

**Read server time and time zone settings.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

- **localtime** (`integer`, required): Seconds since 1970-01-01 00:00:00 (local time)
  - Range: min=1297163644
- **time** (`integer`, required): Seconds since 1970-01-01 00:00:00 UTC.
  - Range: min=1297163644
- **timezone** (`string`, required): Time zone

---

### PUT `/nodes/{node}/time`

**Set time zone.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **timezone** (`string`, required): Time zone. The file '/usr/share/zoneinfo/zone.tab' contains the list of valid names.

---
