# /storage API

### GET `/storage`

**Storage index.**

**Permissions:** Only list entries where you have 'Datastore.Audit' or 'Datastore.AllocateSpace' permissions on '/storage/<storage>'

**Parameters:**

- **type** (`string`, optional): Only list storage of specific type
  - Values: `cephfs`, `cifs`, `dir`, `drbd`, `glusterfs`, `iscsi`, `iscsidirect`, `lvm`, `lvmthin`, `nfs`, `pbs`, `rbd`, `zfs`, `zfspool`

**Returns:** `array`

---

### POST `/storage`

**Create a new storage.**

**Parameters:**

- **authsupported** (`string`, optional): Authsupported.
- **base** (`string`, format: `pve-volume-id`, optional): Base volume. This volume is automatically activated.
- **blocksize** (`string`, optional): block size
- **bwlimit** (`string`, format: `{'clone': {'description': 'bandwidth limit in KiB/s for cloning disks', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'default': {'description': 'default bandwidth limit in KiB/s', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'migration': {'description': 'bandwidth limit in KiB/s for migrating guests (including moving local disks)', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'move': {'description': 'bandwidth limit in KiB/s for moving disks', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'restore': {'description': 'bandwidth limit in KiB/s for restoring guests from backups', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}}`, optional): Set bandwidth/io limits various operations.
- **comstar_hg** (`string`, optional): host group for comstar views
- **comstar_tg** (`string`, optional): target group for comstar views
- **content** (`string`, format: `pve-storage-content-list`, optional): Allowed content types.

NOTE: the value 'rootdir' is used for Containers, and value 'images' for VMs.

- **datastore** (`string`, optional): Proxmox Backup Server datastore name.
- **disable** (`boolean`, optional): Flag to disable the storage.
- **domain** (`string`, optional): CIFS domain.
- **encryption-key** (`string`, optional): Encryption key. Use 'autogen' to generate one automatically without passphrase.
- **export** (`string`, format: `pve-storage-path`, optional): NFS export path.
- **fingerprint** (`string`, optional): Certificate SHA 256 fingerprint.
  - Pattern: `([A-Fa-f0-9]{2}:){31}[A-Fa-f0-9]{2}`
- **format** (`string`, format: `pve-storage-format`, optional): Default image format.
- **fuse** (`boolean`, optional): Mount CephFS through FUSE.
- **is_mountpoint** (`string`, optional): Assume the given path is an externally managed mountpoint and consider the storage offline if it is not mounted. Using a boolean (yes/no) value serves as a shortcut to using the target path in this field.
  - Default: `no`
- **iscsiprovider** (`string`, optional): iscsi provider
- **krbd** (`boolean`, optional): Always access rbd through krbd kernel module.
- **lio_tpg** (`string`, optional): target portal group for Linux LIO targets
- **maxfiles** (`integer`, optional): Maximal number of backup files per VM. Use '0' for unlimted.
  - Range: min=0
- **mkdir** (`boolean`, optional): Create the directory if it doesn't exist.
  - Default: `yes`
- **monhost** (`string`, format: `pve-storage-portal-dns-list`, optional): IP addresses of monitors (for external clusters).
- **mountpoint** (`string`, format: `pve-storage-path`, optional): mount point
- **nodes** (`string`, format: `pve-node-list`, optional): List of cluster node names.
- **nowritecache** (`boolean`, optional): disable write caching on the target
- **options** (`string`, format: `pve-storage-options`, optional): NFS mount options (see 'man nfs')
- **password** (`string`, optional): Password for accessing the share/datastore.
- **path** (`string`, format: `pve-storage-path`, optional): File system path.
- **pool** (`string`, optional): Pool.
- **port** (`integer`, optional): For non default port.
  - Default: `8007`; Range: min=1 max=65535
- **portal** (`string`, format: `pve-storage-portal-dns`, optional): iSCSI portal (IP or DNS name with optional port).
- **prune-backups** (`string`, format: `prune-backups`, optional): The retention options with shorter intervals are processed first with --keep-last being the very first one. Each option covers a specific period of time. We say that backups within this period are covered by this option. The next option does not take care of already covered backups and only considers older backups.
- **redundancy** (`integer`, optional): The redundancy count specifies the number of nodes to which the resource should be deployed. It must be at least 1 and at most the number of nodes in the cluster.
  - Default: `2`; Range: min=1 max=16
- **saferemove** (`boolean`, optional): Zero-out data when removing LVs.
- **saferemove_throughput** (`string`, optional): Wipe throughput (cstream -t parameter value).
- **server** (`string`, format: `pve-storage-server`, optional): Server IP or DNS name.
- **server2** (`string`, format: `pve-storage-server`, optional): Backup volfile server IP or DNS name.
- **share** (`string`, optional): CIFS share.
- **shared** (`boolean`, optional): Mark storage as shared.
- **smbversion** (`string`, optional): SMB protocol version
  - Values: `2.0`, `2.1`, `3.0`
- **sparse** (`boolean`, optional): use sparse volumes
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **subdir** (`string`, format: `pve-storage-path`, optional): Subdir to mount.
- **tagged_only** (`boolean`, optional): Only use logical volumes tagged with 'pve-vm-ID'.
- **target** (`string`, optional): iSCSI target.
- **thinpool** (`string`, format: `pve-storage-vgname`, optional): LVM thin pool LV name.
- **transport** (`string`, optional): Gluster transport: tcp or rdma
  - Values: `tcp`, `rdma`, `unix`
- **type** (`string`, required): Storage type.
  - Values: `cephfs`, `cifs`, `dir`, `drbd`, `glusterfs`, `iscsi`, `iscsidirect`, `lvm`, `lvmthin`, `nfs`, `pbs`, `rbd`, `zfs`, `zfspool`
- **username** (`string`, optional): RBD Id.
- **vgname** (`string`, format: `pve-storage-vgname`, optional): Volume group name.
- **volume** (`string`, optional): Glusterfs Volume.

**Returns:** `object`

- **config** (`object`, optional): Partial, possible server generated, configuration properties.
- **storage** (`string`, required): The ID of the created storage.
- **type** (`string`, required): The type of the created storage.
  - Values: `cephfs`, `cifs`, `dir`, `drbd`, `glusterfs`, `iscsi`, `iscsidirect`, `lvm`, `lvmthin`, `nfs`, `pbs`, `rbd`, `zfs`, `zfspool`

---

### GET `/storage/{storage}`

**Read storage configuration.**

**Parameters:**

- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.

**Returns:** `object`

---

### PUT `/storage/{storage}`

**Update storage configuration.**

**Parameters:**

- **blocksize** (`string`, optional): block size
- **bwlimit** (`string`, format: `{'clone': {'description': 'bandwidth limit in KiB/s for cloning disks', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'default': {'description': 'default bandwidth limit in KiB/s', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'migration': {'description': 'bandwidth limit in KiB/s for migrating guests (including moving local disks)', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'move': {'description': 'bandwidth limit in KiB/s for moving disks', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'restore': {'description': 'bandwidth limit in KiB/s for restoring guests from backups', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}}`, optional): Set bandwidth/io limits various operations.
- **comstar_hg** (`string`, optional): host group for comstar views
- **comstar_tg** (`string`, optional): target group for comstar views
- **content** (`string`, format: `pve-storage-content-list`, optional): Allowed content types.

NOTE: the value 'rootdir' is used for Containers, and value 'images' for VMs.

- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **disable** (`boolean`, optional): Flag to disable the storage.
- **domain** (`string`, optional): CIFS domain.
- **encryption-key** (`string`, optional): Encryption key. Use 'autogen' to generate one automatically without passphrase.
- **fingerprint** (`string`, optional): Certificate SHA 256 fingerprint.
  - Pattern: `([A-Fa-f0-9]{2}:){31}[A-Fa-f0-9]{2}`
- **format** (`string`, format: `pve-storage-format`, optional): Default image format.
- **fuse** (`boolean`, optional): Mount CephFS through FUSE.
- **is_mountpoint** (`string`, optional): Assume the given path is an externally managed mountpoint and consider the storage offline if it is not mounted. Using a boolean (yes/no) value serves as a shortcut to using the target path in this field.
  - Default: `no`
- **krbd** (`boolean`, optional): Always access rbd through krbd kernel module.
- **lio_tpg** (`string`, optional): target portal group for Linux LIO targets
- **maxfiles** (`integer`, optional): Maximal number of backup files per VM. Use '0' for unlimted.
  - Range: min=0
- **mkdir** (`boolean`, optional): Create the directory if it doesn't exist.
  - Default: `yes`
- **monhost** (`string`, format: `pve-storage-portal-dns-list`, optional): IP addresses of monitors (for external clusters).
- **mountpoint** (`string`, format: `pve-storage-path`, optional): mount point
- **nodes** (`string`, format: `pve-node-list`, optional): List of cluster node names.
- **nowritecache** (`boolean`, optional): disable write caching on the target
- **options** (`string`, format: `pve-storage-options`, optional): NFS mount options (see 'man nfs')
- **password** (`string`, optional): Password for accessing the share/datastore.
- **pool** (`string`, optional): Pool.
- **port** (`integer`, optional): For non default port.
  - Default: `8007`; Range: min=1 max=65535
- **prune-backups** (`string`, format: `prune-backups`, optional): The retention options with shorter intervals are processed first with --keep-last being the very first one. Each option covers a specific period of time. We say that backups within this period are covered by this option. The next option does not take care of already covered backups and only considers older backups.
- **redundancy** (`integer`, optional): The redundancy count specifies the number of nodes to which the resource should be deployed. It must be at least 1 and at most the number of nodes in the cluster.
  - Default: `2`; Range: min=1 max=16
- **saferemove** (`boolean`, optional): Zero-out data when removing LVs.
- **saferemove_throughput** (`string`, optional): Wipe throughput (cstream -t parameter value).
- **server** (`string`, format: `pve-storage-server`, optional): Server IP or DNS name.
- **server2** (`string`, format: `pve-storage-server`, optional): Backup volfile server IP or DNS name.
- **shared** (`boolean`, optional): Mark storage as shared.
- **smbversion** (`string`, optional): SMB protocol version
  - Values: `2.0`, `2.1`, `3.0`
- **sparse** (`boolean`, optional): use sparse volumes
- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.
- **subdir** (`string`, format: `pve-storage-path`, optional): Subdir to mount.
- **tagged_only** (`boolean`, optional): Only use logical volumes tagged with 'pve-vm-ID'.
- **transport** (`string`, optional): Gluster transport: tcp or rdma
  - Values: `tcp`, `rdma`, `unix`
- **username** (`string`, optional): RBD Id.

**Returns:** `object`

- **config** (`object`, optional): Partial, possible server generated, configuration properties.
- **storage** (`string`, required): The ID of the created storage.
- **type** (`string`, required): The type of the created storage.
  - Values: `cephfs`, `cifs`, `dir`, `drbd`, `glusterfs`, `iscsi`, `iscsidirect`, `lvm`, `lvmthin`, `nfs`, `pbs`, `rbd`, `zfs`, `zfspool`

---

### DELETE `/storage/{storage}`

**Delete storage configuration.**

**Parameters:**

- **storage** (`string`, format: `pve-storage-id`, required): The storage identifier.

---
