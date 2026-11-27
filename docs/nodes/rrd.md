# /nodes/{node}/rrd

### GET `/nodes/{node}/rrd`

**Read node RRD statistics (returns PNG)**

**Parameters:**

- **cf** (`string`, optional): The RRD consolidation function
  - Values: `AVERAGE`, `MAX`
- **ds** (`string`, format: `pve-configid-list`, required): The list of datasources you want to display.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **timeframe** (`string`, required): Specify the time frame you are interested in.
  - Values: `hour`, `day`, `week`, `month`, `year`

**Returns:** `object`

- **filename** (`string`, required): No description

---
