# /nodes/{node}/syslog

### GET `/nodes/{node}/syslog`

**Read system log**

**Parameters:**

- **limit** (`integer`, optional): No description
  - Range: min=0
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, optional): Service ID
- **since** (`string`, optional): Display all log since this date-time string.
  - Pattern: `^\d{4}-\d{2}-\d{2}( \d{2}:\d{2}(:\d{2})?)?$`
- **start** (`integer`, optional): No description
  - Range: min=0
- **until** (`string`, optional): Display all log until this date-time string.
  - Pattern: `^\d{4}-\d{2}-\d{2}( \d{2}:\d{2}(:\d{2})?)?$`

**Returns:** `array`

---
