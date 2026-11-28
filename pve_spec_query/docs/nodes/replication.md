# /nodes/{node}/replication

### GET `/nodes/{node}/replication`

**List status of all replication jobs on this node.**

**Permissions:** Requires the VM.Audit permission on /vms/<vmid>.

**Parameters:**

- **guest** (`integer`, format: `pve-vmid`, optional): Only list replication jobs for this guest.
  - Range: min=1
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/replication/{id}`

**Directory index.**

**Parameters:**

- **id** (`string`, format: `pve-replication-job-id`, required): Replication Job ID. The ID is composed of a Guest ID and a job number, separated by a hyphen, i.e. '<GUEST>-<JOBNUM>'.
  - Pattern: `[1-9][0-9]{2,8}-\d{1,9}`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/replication/{id}/status`

**Get replication job status.**

**Permissions:** Requires the VM.Audit permission on /vms/<vmid>.

**Parameters:**

- **id** (`string`, format: `pve-replication-job-id`, required): Replication Job ID. The ID is composed of a Guest ID and a job number, separated by a hyphen, i.e. '<GUEST>-<JOBNUM>'.
  - Pattern: `[1-9][0-9]{2,8}-\d{1,9}`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

---

### GET `/nodes/{node}/replication/{id}/log`

**Read replication job log.**

**Permissions:** Requires the VM.Audit permission on /vms/<vmid>, or 'Sys.Audit' on '/nodes/<node>'

**Parameters:**

- **id** (`string`, format: `pve-replication-job-id`, required): Replication Job ID. The ID is composed of a Guest ID and a job number, separated by a hyphen, i.e. '<GUEST>-<JOBNUM>'.
  - Pattern: `[1-9][0-9]{2,8}-\d{1,9}`
- **limit** (`integer`, optional): No description
  - Range: min=0
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **start** (`integer`, optional): No description
  - Range: min=0

**Returns:** `array`

---

### POST `/nodes/{node}/replication/{id}/schedule_now`

**Schedule replication job to start as soon as possible.**

**Parameters:**

- **id** (`string`, format: `pve-replication-job-id`, required): Replication Job ID. The ID is composed of a Guest ID and a job number, separated by a hyphen, i.e. '<GUEST>-<JOBNUM>'.
  - Pattern: `[1-9][0-9]{2,8}-\d{1,9}`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---
