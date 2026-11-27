# /nodes/{node}/rrddata

### GET `/nodes/{node}/rrddata`

**Read node RRD statistics**

**Parameters:**

- **cf** (`string`, optional): The RRD consolidation function
  - Values: `AVERAGE`, `MAX`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **timeframe** (`string`, required): Specify the time frame you are interested in.
  - Values: `hour`, `day`, `week`, `month`, `year`

**Returns:** `array`

---
