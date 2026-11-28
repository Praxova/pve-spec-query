# /nodes/{node}/ceph

### GET `/nodes/{node}/ceph`

**Directory index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/ceph/osd`

**Get Ceph osd list/tree.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

---

### POST `/nodes/{node}/ceph/osd`

**Create OSD**

**Parameters:**

- **crush-device-class** (`string`, optional): Set the device class of the OSD in crush.
- **db_dev** (`string`, optional): Block device name for block.db.
- **db_size** (`number`, optional): Size in GiB for block.db.
  - Default: `bluestore_block_db_size or 10% of OSD size`; Range: min=1
- **dev** (`string`, required): Block device name.
- **encrypted** (`boolean`, optional): Enables encryption of the OSD.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **wal_dev** (`string`, optional): Block device name for block.wal.
- **wal_size** (`number`, optional): Size in GiB for block.wal.
  - Default: `bluestore_block_wal_size or 1% of OSD size`; Range: min=0.5

**Returns:** `string`

---

### DELETE `/nodes/{node}/ceph/osd/{osdid}`

**Destroy OSD**

**Parameters:**

- **cleanup** (`boolean`, optional): If set, we remove partition table entries.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **osdid** (`integer`, required): OSD ID

**Returns:** `string`

---

### POST `/nodes/{node}/ceph/osd/{osdid}/in`

**ceph osd in**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **osdid** (`integer`, required): OSD ID

---

### POST `/nodes/{node}/ceph/osd/{osdid}/out`

**ceph osd out**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **osdid** (`integer`, required): OSD ID

---

### POST `/nodes/{node}/ceph/osd/{osdid}/scrub`

**Instruct the OSD to scrub.**

**Parameters:**

- **deep** (`boolean`, optional): If set, instructs a deep scrub instead of a normal one.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **osdid** (`integer`, required): OSD ID

---

### GET `/nodes/{node}/ceph/mds`

**MDS directory index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/ceph/mds/{name}`

**Create Ceph Metadata Server (MDS)**

**Parameters:**

- **hotstandby** (`boolean`, optional): Determines whether a ceph-mds daemon should poll and replay the log of an active MDS. Faster switch on MDS failure, but needs more idle resources.
  - Default: `0`
- **name** (`string`, optional): The ID for the mds, when omitted the same as the nodename
  - Default: `nodename`; Pattern: `[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### DELETE `/nodes/{node}/ceph/mds/{name}`

**Destroy Ceph Metadata Server**

**Parameters:**

- **name** (`string`, required): The name (ID) of the mds
  - Pattern: `[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### GET `/nodes/{node}/ceph/mgr`

**MGR directory index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/ceph/mgr/{id}`

**Create Ceph Manager**

**Parameters:**

- **id** (`string`, optional): The ID for the manager, when omitted the same as the nodename
  - Pattern: `[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### DELETE `/nodes/{node}/ceph/mgr/{id}`

**Destroy Ceph Manager.**

**Parameters:**

- **id** (`string`, required): The ID of the manager
  - Pattern: `[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### GET `/nodes/{node}/ceph/mon`

**Get Ceph monitor list.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/ceph/mon/{monid}`

**Create Ceph Monitor and Manager**

**Parameters:**

- **mon-address** (`string`, format: `ip`, optional): Overwrites autodetected monitor IP address. Must be in the public network of ceph.
- **monid** (`string`, optional): The ID for the monitor, when omitted the same as the nodename
  - Pattern: `[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### DELETE `/nodes/{node}/ceph/mon/{monid}`

**Destroy Ceph Monitor and Manager.**

**Parameters:**

- **monid** (`string`, required): Monitor ID
  - Pattern: `[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### GET `/nodes/{node}/ceph/fs`

**Directory index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/ceph/fs/{name}`

**Create a Ceph filesystem**

**Parameters:**

- **add-storage** (`boolean`, optional): Configure the created CephFS as storage for this cluster.
  - Default: `0`
- **name** (`string`, optional): The ceph filesystem name.
  - Default: `cephfs`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pg_num** (`integer`, optional): Number of placement groups for the backing data pool. The metadata pool will use a quarter of this.
  - Default: `128`; Range: min=8 max=32768

**Returns:** `string`

---

### GET `/nodes/{node}/ceph/disks`

**List local disks.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **type** (`string`, optional): Only list specific types of disks.
  - Values: `unused`, `journal_disks`

**Returns:** `array`

---

### GET `/nodes/{node}/ceph/config`

**Get Ceph configuration.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### GET `/nodes/{node}/ceph/configdb`

**Get Ceph configuration database.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/ceph/init`

**Create initial ceph default configuration and setup symlinks.**

**Parameters:**

- **cluster-network** (`string`, format: `CIDR`, optional): Declare a separate cluster network, OSDs will routeheartbeat, object replication and recovery traffic over it
- **disable_cephx** (`boolean`, optional): Disable cephx authentication.

WARNING: cephx is a security feature protecting against man-in-the-middle attacks. Only consider disabling cephx if your network is private!
  - Default: `0`
- **min_size** (`integer`, optional): Minimum number of available replicas per object to allow I/O
  - Default: `2`; Range: min=1 max=7
- **network** (`string`, format: `CIDR`, optional): Use specific network for all ceph related traffic
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pg_bits** (`integer`, optional): Placement group bits, used to specify the default number of placement groups.

NOTE: 'osd pool default pg num' does not work for default pools.
  - Default: `6`; Range: min=6 max=14
- **size** (`integer`, optional): Targeted number of replicas per object
  - Default: `3`; Range: min=1 max=7

---

### POST `/nodes/{node}/ceph/stop`

**Stop ceph services.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, optional): Ceph service name.
  - Default: `ceph.target`; Pattern: `(ceph|mon|mds|osd|mgr)(\.[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?)?`

**Returns:** `string`

---

### POST `/nodes/{node}/ceph/start`

**Start ceph services.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, optional): Ceph service name.
  - Default: `ceph.target`; Pattern: `(ceph|mon|mds|osd|mgr)(\.[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?)?`

**Returns:** `string`

---

### POST `/nodes/{node}/ceph/restart`

**Restart ceph services.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, optional): Ceph service name.
  - Default: `ceph.target`; Pattern: `(mon|mds|osd|mgr)(\.[a-zA-Z0-9]([a-zA-Z0-9\-]*[a-zA-Z0-9])?)?`

**Returns:** `string`

---

### GET `/nodes/{node}/ceph/status`

**Get ceph status.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

---

### GET `/nodes/{node}/ceph/pools`

**List all pools.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/ceph/pools`

**Create POOL**

**Parameters:**

- **add_storages** (`boolean`, optional): Configure VM and CT storage using the new pool.
- **application** (`string`, optional): The application of the pool.
  - Default: `rbd`; Values: `rbd`, `cephfs`, `rgw`
- **crush_rule** (`string`, optional): The rule to use for mapping object placement in the cluster.
- **min_size** (`integer`, optional): Minimum number of replicas per object
  - Default: `2`; Range: min=1 max=7
- **name** (`string`, required): The name of the pool. It must be unique.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pg_autoscale_mode** (`string`, optional): The automatic PG scaling mode of the pool.
  - Default: `warn`; Values: `on`, `off`, `warn`
- **pg_num** (`integer`, optional): Number of placement groups.
  - Default: `128`; Range: min=8 max=32768
- **size** (`integer`, optional): Number of replicas per object
  - Default: `3`; Range: min=1 max=7

**Returns:** `string`

---

### PUT `/nodes/{node}/ceph/pools/{name}`

**Change POOL settings**

**Parameters:**

- **application** (`string`, optional): The application of the pool.
  - Values: `rbd`, `cephfs`, `rgw`
- **crush_rule** (`string`, optional): The rule to use for mapping object placement in the cluster.
- **min_size** (`integer`, optional): Minimum number of replicas per object
  - Range: min=1 max=7
- **name** (`string`, required): The name of the pool. It must be unique.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pg_autoscale_mode** (`string`, optional): The automatic PG scaling mode of the pool.
  - Values: `on`, `off`, `warn`
- **pg_num** (`integer`, optional): Number of placement groups.
  - Range: min=8 max=32768
- **size** (`integer`, optional): Number of replicas per object
  - Range: min=1 max=7

**Returns:** `string`

---

### DELETE `/nodes/{node}/ceph/pools/{name}`

**Destroy pool**

**Parameters:**

- **force** (`boolean`, optional): If true, destroys pool even if in use
  - Default: `0`
- **name** (`string`, required): The name of the pool. It must be unique.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **remove_storages** (`boolean`, optional): Remove all pveceph-managed storages configured for this pool
  - Default: `0`

**Returns:** `string`

---

### GET `/nodes/{node}/ceph/flags`

**get all set ceph flags**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### POST `/nodes/{node}/ceph/flags/{flag}`

**Set a specific ceph flag**

**Parameters:**

- **flag** (`string`, required): The ceph flag to set
  - Values: `nobackfill`, `nodeep-scrub`, `nodown`, `noin`, `noout`, `norebalance`, `norecover`, `noscrub`, `notieragent`, `noup`, `pause`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

---

### DELETE `/nodes/{node}/ceph/flags/{flag}`

**Unset a ceph flag**

**Parameters:**

- **flag** (`string`, required): The ceph flag to unset
  - Values: `nobackfill`, `nodeep-scrub`, `nodown`, `noin`, `noout`, `norebalance`, `norecover`, `noscrub`, `notieragent`, `noup`, `pause`
- **node** (`string`, format: `pve-node`, required): The cluster node name.

---

### GET `/nodes/{node}/ceph/crush`

**Get OSD crush map**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### GET `/nodes/{node}/ceph/log`

**Read ceph log**

**Parameters:**

- **limit** (`integer`, optional): No description
  - Range: min=0
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **start** (`integer`, optional): No description
  - Range: min=0

**Returns:** `array`

---

### GET `/nodes/{node}/ceph/rules`

**List ceph rules.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---
