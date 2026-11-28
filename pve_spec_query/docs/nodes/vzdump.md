# /nodes/{node}/vzdump

### POST `/nodes/{node}/vzdump`

**Create backup.**

**Permissions:** The user needs 'VM.Backup' permissions on any VM, and 'Datastore.AllocateSpace' on the backup storage. The 'maxfiles', 'prune-backups', 'tmpdir', 'dumpdir', 'script', 'bwlimit' and 'ionice' parameters are restricted to the 'root@pam' user.

**Parameters:**

- **all** (`boolean`, optional): Backup all known guest systems on this host.
  - Default: `0`
- **bwlimit** (`integer`, optional): Limit I/O bandwidth (KBytes per second).
  - Default: `0`; Range: min=0
- **compress** (`string`, optional): Compress dump file.
  - Default: `0`; Values: `0`, `1`, `gzip`, `lzo`, `zstd`
- **dumpdir** (`string`, optional): Store resulting files to specified directory.
- **exclude** (`string`, format: `pve-vmid-list`, optional): Exclude specified guest systems (assumes --all)
- **exclude-path** (`string`, format: `string-alist`, optional): Exclude certain files/directories (shell globs).
- **ionice** (`integer`, optional): Set CFQ ionice priority.
  - Default: `7`; Range: min=0 max=8
- **lockwait** (`integer`, optional): Maximal time to wait for the global lock (minutes).
  - Default: `180`; Range: min=0
- **mailnotification** (`string`, optional): Specify when to send an email
  - Default: `always`; Values: `always`, `failure`
- **mailto** (`string`, format: `string-list`, optional): Comma-separated list of email addresses that should receive email notifications.
- **maxfiles** (`integer`, optional): Maximal number of backup files per guest system.
  - Default: `1`; Range: min=1
- **mode** (`string`, optional): Backup mode.
  - Default: `snapshot`; Values: `snapshot`, `suspend`, `stop`
- **node** (`string`, format: `pve-node`, optional): Only run if executed on this node.
- **pigz** (`integer`, optional): Use pigz instead of gzip when N>0. N=1 uses half of cores, N>1 uses N as thread count.
  - Default: `0`
- **pool** (`string`, optional): Backup all known guest systems included in the specified pool.
- **prune-backups** (`string`, format: `prune-backups`, optional): Use these retention options instead of those from the storage configuration.
- **quiet** (`boolean`, optional): Be quiet.
  - Default: `0`
- **remove** (`boolean`, optional): Remove old backup files if there are more than 'maxfiles' backup files.
  - Default: `1`
- **script** (`string`, optional): Use specified hook script.
- **size** (`integer`, optional): Unused, will be removed in a future release.
  - Default: `1024`; Range: min=500
- **stdexcludes** (`boolean`, optional): Exclude temporary files and logs.
  - Default: `1`
- **stdout** (`boolean`, optional): Write tar to stdout, not to a file.
- **stop** (`boolean`, optional): Stop running backup jobs on this host.
  - Default: `0`
- **stopwait** (`integer`, optional): Maximal time to wait until a guest system is stopped (minutes).
  - Default: `10`; Range: min=0
- **storage** (`string`, format: `pve-storage-id`, optional): Store resulting file to this storage.
- **tmpdir** (`string`, optional): Store temporary files to specified directory.
- **vmid** (`string`, format: `pve-vmid-list`, optional): The ID of the guest system you want to backup.
- **zstd** (`integer`, optional): Zstd threads. N=0 uses half of the available cores, N>0 uses N as thread count.
  - Default: `1`

**Returns:** `string`

---

### GET `/nodes/{node}/vzdump/extractconfig`

**Extract configuration from vzdump backup archive.**

**Permissions:** The user needs 'VM.Backup' permissions on the backed up guest ID, and 'Datastore.AllocateSpace' on the backup storage.

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **volume** (`string`, required): Volume identifier

**Returns:** `string`

---
