# /nodes/{node}/tasks

### GET `/nodes/{node}/tasks`

**Read task list for one node (finished tasks).**

**Permissions:** List task associated with the current user, or all task the user has 'Sys.Audit' permissions on /nodes/<node> (the <node> the task runs on).

**Parameters:**

- **errors** (`boolean`, optional): No description
  - Default: `0`
- **limit** (`integer`, optional): Only list this amount of tasks.
  - Default: `50`; Range: min=0
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **source** (`string`, optional): List archived, active or all tasks.
  - Default: `archive`; Values: `archive`, `active`, `all`
- **start** (`integer`, optional): List tasks beginning from this offset.
  - Default: `0`; Range: min=0
- **typefilter** (`string`, optional): Only list tasks of this type (e.g., vzstart, vzdump).
- **userfilter** (`string`, optional): Only list tasks from this user.
- **vmid** (`integer`, format: `pve-vmid`, optional): Only list tasks for this VM.
  - Range: min=1

**Returns:** `array`

---

### GET `/nodes/{node}/tasks/{upid}`

****

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **upid** (`string`, required): No description

**Returns:** `array`

---

### DELETE `/nodes/{node}/tasks/{upid}`

**Stop a task.**

**Permissions:** The user needs 'Sys.Modify' permissions on '/nodes/<node>' if the task does not belong to him.

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **upid** (`string`, required): No description

---

### GET `/nodes/{node}/tasks/{upid}/log`

**Read task log.**

**Permissions:** The user needs 'Sys.Audit' permissions on '/nodes/<node>' if the task does not belong to him.

**Parameters:**

- **limit** (`integer`, optional): No description
  - Default: `50`; Range: min=0
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **start** (`integer`, optional): No description
  - Default: `0`; Range: min=0
- **upid** (`string`, required): No description

**Returns:** `array`

---

### GET `/nodes/{node}/tasks/{upid}/status`

**Read task status.**

**Permissions:** The user needs 'Sys.Audit' permissions on '/nodes/<node>' if the task does not belong to him.

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **upid** (`string`, required): No description

**Returns:** `object`

- **pid** (`integer`, required): No description
- **status** (`string`, required): No description
  - Values: `running`, `stopped`

---
