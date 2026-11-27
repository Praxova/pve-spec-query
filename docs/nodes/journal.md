# /nodes/{node}/journal

### GET `/nodes/{node}/journal`

**Read Journal**

**Parameters:**

- **endcursor** (`string`, optional): End before the given Cursor. Conflicts with 'until'
- **lastentries** (`integer`, optional): Limit to the last X lines. Conflicts with a range.
  - Range: min=0
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **since** (`integer`, optional): Display all log since this UNIX epoch. Conflicts with 'startcursor'.
  - Range: min=0
- **startcursor** (`string`, optional): Start after the given Cursor. Conflicts with 'since'
- **until** (`integer`, optional): Display all log until this UNIX epoch. Conflicts with 'endcursor'.
  - Range: min=0

**Returns:** `array`

---
