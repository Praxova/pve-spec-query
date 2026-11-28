# /nodes/{node}/lxc

### GET `/nodes/{node}/lxc`

**LXC container index (per node).**

**Permissions:** Only list CTs where you have VM.Audit permissons on /vms/<vmid>.

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/lxc`

**Create or restore a container.**

**Permissions:** You need 'VM.Allocate' permissions on /vms/{vmid} or on the VM pool /pool/{pool}. For restore, it is enough if the user has 'VM.Backup' permission and the VM already exists. You also need 'Datastore.AllocateSpace' permissions on the storage.

**Parameters:**

- **arch** (`string`, optional): OS architecture type.
  - Default: `amd64`; Values: `amd64`, `i386`, `arm64`, `armhf`
- **bwlimit** (`number`, optional): Override I/O bandwidth limit (in KiB/s).
  - Default: `restore limit from datacenter or storage config`; Range: min=0
- **cmode** (`string`, optional): Console mode. By default, the console command tries to open a connection to one of the available tty devices. By setting cmode to 'console' it tries to attach to /dev/console instead. If you set cmode to 'shell', it simply invokes a shell inside the container (no login).
  - Default: `tty`; Values: `shell`, `console`, `tty`
- **console** (`boolean`, optional): Attach a console device (/dev/console) to the container.
  - Default: `1`
- **cores** (`integer`, optional): The number of cores assigned to the container. A container can use all available cores by default.
  - Range: min=1 max=8192
- **cpulimit** (`number`, optional): Limit of CPU usage.

NOTE: If the computer has 2 CPUs, it has a total of '2' CPU time. Value '0' indicates no CPU limit.
  - Default: `0`; Range: min=0 max=8192
- **cpuunits** (`integer`, optional): CPU weight for a VM. Argument is used in the kernel fair scheduler. The larger the number is, the more CPU time this VM gets. Number is relative to the weights of all the other running VMs.

NOTE: You can disable fair-scheduler configuration by setting this to 0.
  - Default: `1024`; Range: min=0 max=500000
- **debug** (`boolean`, optional): Try to be more verbose. For now this only enables debug log-level on start.
  - Default: `0`
- **description** (`string`, optional): Container description. Only used on the configuration web interface.
- **features** (`string`, format: `{'force_rw_sys': {'default': 0, 'description': 'Mount /sys in unprivileged containers as `rw` instead of `mixed`. This can break networking under newer (>= v245) systemd-network use.', 'optional': 1, 'type': 'boolean'}, 'fuse': {'default': 0, 'description': "Allow using 'fuse' file systems in a container. Note that interactions between fuse and the freezer cgroup can potentially cause I/O deadlocks.", 'optional': 1, 'type': 'boolean'}, 'keyctl': {'default': 0, 'description': 'For unprivileged containers only: Allow the use of the keyctl() system call. This is required to use docker inside a container. By default unprivileged containers will see this system call as non-existent. This is mostly a workaround for systemd-networkd, as it will treat it as a fatal error when some keyctl() operations are denied by the kernel due to lacking permissions. Essentially, you can choose between running systemd-networkd or docker.', 'optional': 1, 'type': 'boolean'}, 'mknod': {'default': 0, 'description': 'Allow unprivileged containers to use mknod() to add certain device nodes. This requires a kernel with seccomp trap to user space support (5.3 or newer). This is experimental.', 'optional': 1, 'type': 'boolean'}, 'mount': {'description': "Allow mounting file systems of specific types. This should be a list of file system types as used with the mount command. Note that this can have negative effects on the container's security. With access to a loop device, mounting a file can circumvent the mknod permission of the devices cgroup, mounting an NFS file system can block the host's I/O completely and prevent it from rebooting, etc.", 'format_description': 'fstype;fstype;...', 'optional': 1, 'pattern': '(?^:[a-zA-Z0-9_; ]+)', 'type': 'string'}, 'nesting': {'default': 0, 'description': 'Allow nesting. Best used with unprivileged containers with additional id mapping. Note that this will expose procfs and sysfs contents of the host to the guest.', 'optional': 1, 'type': 'boolean'}}`, optional): Allow containers access to advanced features.
- **force** (`boolean`, optional): Allow to overwrite existing container.
- **hookscript** (`string`, format: `pve-volume-id`, optional): Script that will be exectued during various steps in the containers lifetime.
- **hostname** (`string`, format: `dns-name`, optional): Set a host name for the container.
- **ignore-unpack-errors** (`boolean`, optional): Ignore errors when extracting the template.
- **lock** (`string`, optional): Lock/unlock the VM.
  - Values: `backup`, `create`, `destroyed`, `disk`, `fstrim`, `migrate`, `mounted`, `rollback`, `snapshot`, `snapshot-delete`
- **memory** (`integer`, optional): Amount of RAM for the VM in MB.
  - Default: `512`; Range: min=16
- **mp[n]** (`string`, format: `{'acl': {'description': 'Explicitly enable or disable ACL support.', 'optional': 1, 'type': 'boolean'}, 'backup': {'description': 'Whether to include the mount point in backups.', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Whether to include the mount point in backups (only used for volume mount points).'}, 'mountoptions': {'description': 'Extra mount options for rootfs/mps.', 'format_description': 'opt[;opt...]', 'optional': 1, 'pattern': '(?^:(?^:(noatime|nodev|nosuid|noexec))(;(?^:(noatime|nodev|nosuid|noexec)))*)', 'type': 'string'}, 'mp': {'description': 'Path to the mount point as seen from inside the container (must not contain symlinks).', 'format': 'pve-lxc-mp-string', 'format_description': 'Path', 'type': 'string', 'verbose_description': 'Path to the mount point as seen from inside the container.\n\nNOTE: Must not contain any symlinks for security reasons.'}, 'quota': {'description': 'Enable user quotas inside the container (not supported with zfs subvolumes)', 'optional': 1, 'type': 'boolean'}, 'replicate': {'default': 1, 'description': 'Will include this volume to a storage replica job.', 'optional': 1, 'type': 'boolean'}, 'ro': {'description': 'Read-only mount point', 'optional': 1, 'type': 'boolean'}, 'shared': {'default': 0, 'description': "Mark this non-volume mount point as available on multiple nodes (see 'nodes')", 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this non-volume mount point as available on all nodes.\n\nWARNING: This option does not share the mount point automatically, it assumes it is shared already!'}, 'size': {'description': 'Volume size (read only value).', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'default_key': 1, 'description': 'Volume, device or directory to mount into the container.', 'format': 'pve-lxc-mp-string', 'format_description': 'volume', 'type': 'string'}}`, optional): Use volume as container mount point.
- **nameserver** (`string`, format: `address-list`, optional): Sets DNS server IP address for a container. Create will automatically use the setting from the host if you neither set searchdomain nor nameserver.
- **net[n]** (`string`, format: `{'bridge': {'description': 'Bridge to attach the network device to.', 'format_description': 'bridge', 'optional': 1, 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'firewall': {'description': "Controls whether this interface's firewall rules should be used.", 'optional': 1, 'type': 'boolean'}, 'gw': {'description': 'Default gateway for IPv4 traffic.', 'format': 'ipv4', 'format_description': 'GatewayIPv4', 'optional': 1, 'type': 'string'}, 'gw6': {'description': 'Default gateway for IPv6 traffic.', 'format': 'ipv6', 'format_description': 'GatewayIPv6', 'optional': 1, 'type': 'string'}, 'hwaddr': {'description': 'The interface MAC address. This is dynamically allocated by default, but you can set that statically if needed, for example to always have the same link-local IPv6 address. (lxc.network.hwaddr)', 'format': 'mac-addr', 'format_description': 'XX:XX:XX:XX:XX:XX', 'optional': 1, 'type': 'string', 'verbose_description': 'A common MAC address with the I/G (Individual/Group) bit not set.'}, 'ip': {'description': 'IPv4 address in CIDR format.', 'format': 'pve-ipv4-config', 'format_description': '(IPv4/CIDR|dhcp|manual)', 'optional': 1, 'type': 'string'}, 'ip6': {'description': 'IPv6 address in CIDR format.', 'format': 'pve-ipv6-config', 'format_description': '(IPv6/CIDR|auto|dhcp|manual)', 'optional': 1, 'type': 'string'}, 'mtu': {'description': 'Maximum transfer unit of the interface. (lxc.network.mtu)', 'minimum': 64, 'optional': 1, 'type': 'integer'}, 'name': {'description': 'Name of the network device as seen from inside the container. (lxc.network.name)', 'format_description': 'string', 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'rate': {'description': 'Apply rate limiting to the interface', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'tag': {'description': 'VLAN tag for this interface.', 'maximum': 4094, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'trunks': {'description': 'VLAN ids to pass through the interface', 'format_description': 'vlanid[;vlanid...]', 'optional': 1, 'pattern': '(?^:\\d+(?:;\\d+)*)', 'type': 'string'}, 'type': {'description': 'Network interface type.', 'enum': ['veth'], 'optional': 1, 'type': 'string'}}`, optional): Specifies network interfaces for the container.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **onboot** (`boolean`, optional): Specifies whether a VM will be started during system bootup.
  - Default: `0`
- **ostemplate** (`string`, required): The OS template or backup file.
- **ostype** (`string`, optional): OS type. This is used to setup configuration inside the container, and corresponds to lxc setup scripts in /usr/share/lxc/config/<ostype>.common.conf. Value 'unmanaged' can be used to skip and OS specific setup.
  - Values: `debian`, `ubuntu`, `centos`, `fedora`, `opensuse`, `archlinux`, `alpine`, `gentoo`, `unmanaged`
- **password** (`string`, optional): Sets root password inside container.
- **pool** (`string`, format: `pve-poolid`, optional): Add the VM to the specified pool.
- **protection** (`boolean`, optional): Sets the protection flag of the container. This will prevent the CT or CT's disk remove/update operation.
  - Default: `0`
- **restore** (`boolean`, optional): Mark this as restore task.
- **rootfs** (`string`, format: `{'acl': {'description': 'Explicitly enable or disable ACL support.', 'optional': 1, 'type': 'boolean'}, 'mountoptions': {'description': 'Extra mount options for rootfs/mps.', 'format_description': 'opt[;opt...]', 'optional': 1, 'pattern': '(?^:(?^:(noatime|nodev|nosuid|noexec))(;(?^:(noatime|nodev|nosuid|noexec)))*)', 'type': 'string'}, 'quota': {'description': 'Enable user quotas inside the container (not supported with zfs subvolumes)', 'optional': 1, 'type': 'boolean'}, 'replicate': {'default': 1, 'description': 'Will include this volume to a storage replica job.', 'optional': 1, 'type': 'boolean'}, 'ro': {'description': 'Read-only mount point', 'optional': 1, 'type': 'boolean'}, 'shared': {'default': 0, 'description': "Mark this non-volume mount point as available on multiple nodes (see 'nodes')", 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this non-volume mount point as available on all nodes.\n\nWARNING: This option does not share the mount point automatically, it assumes it is shared already!'}, 'size': {'description': 'Volume size (read only value).', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'default_key': 1, 'description': 'Volume, device or directory to mount into the container.', 'format': 'pve-lxc-mp-string', 'format_description': 'volume', 'type': 'string'}}`, optional): Use volume as container root.
- **searchdomain** (`string`, format: `dns-name-list`, optional): Sets DNS search domains for a container. Create will automatically use the setting from the host if you neither set searchdomain nor nameserver.
- **ssh-public-keys** (`string`, optional): Setup public SSH keys (one key per line, OpenSSH format).
- **start** (`boolean`, optional): Start the CT after its creation finished successfully.
  - Default: `0`
- **startup** (`string`, format: `pve-startup-order`, optional): Startup and shutdown behavior. Order is a non-negative number defining the general startup order. Shutdown in done with reverse ordering. Additionally you can set the 'up' or 'down' delay in seconds, which specifies a delay to wait before the next VM is started or stopped.
- **storage** (`string`, format: `pve-storage-id`, optional): Default Storage.
  - Default: `local`
- **swap** (`integer`, optional): Amount of SWAP for the VM in MB.
  - Default: `512`; Range: min=0
- **tags** (`string`, format: `pve-tag-list`, optional): Tags of the Container. This is only meta information.
- **template** (`boolean`, optional): Enable/disable Template.
  - Default: `0`
- **timezone** (`string`, format: `pve-ct-timezone`, optional): Time zone to use in the container. If option isn't set, then nothing will be done. Can be set to 'host' to match the host time zone, or an arbitrary time zone option from /usr/share/zoneinfo/zone.tab
- **tty** (`integer`, optional): Specify the number of tty available to the container
  - Default: `2`; Range: min=0 max=6
- **unique** (`boolean`, optional): Assign a unique random ethernet address.
- **unprivileged** (`boolean`, optional): Makes the container run as unprivileged user. (Should not be modified manually.)
  - Default: `0`
- **unused[n]** (`string`, format: `{'volume': {'default_key': 1, 'description': 'The volume that is not used currently.', 'format': 'pve-volume-id', 'format_description': 'volume', 'type': 'string'}}`, optional): Reference to unused volumes. This is used internally, and should not be modified manually.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/lxc/{vmid}`

**Directory index**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### DELETE `/nodes/{node}/lxc/{vmid}`

**Destroy the container (also delete all uses files).**

**Parameters:**

- **force** (`boolean`, optional): Force destroy, even if running.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **purge** (`boolean`, optional): Remove container from all related configurations. For example, backup jobs, replication jobs or HA. Related ACLs and Firewall entries will *always* be removed.
  - Default: `0`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/lxc/{vmid}/config`

**Get container configuration.**

**Parameters:**

- **current** (`boolean`, optional): Get current values (instead of pending values).
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapshot** (`string`, format: `pve-configid`, optional): Fetch config values from given snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **arch** (`string`, optional): OS architecture type.
  - Default: `amd64`; Values: `amd64`, `i386`, `arm64`, `armhf`
- **cmode** (`string`, optional): Console mode. By default, the console command tries to open a connection to one of the available tty devices. By setting cmode to 'console' it tries to attach to /dev/console instead. If you set cmode to 'shell', it simply invokes a shell inside the container (no login).
  - Default: `tty`; Values: `shell`, `console`, `tty`
- **console** (`boolean`, optional): Attach a console device (/dev/console) to the container.
  - Default: `1`
- **cores** (`integer`, optional): The number of cores assigned to the container. A container can use all available cores by default.
  - Range: min=1 max=8192
- **cpulimit** (`number`, optional): Limit of CPU usage.

NOTE: If the computer has 2 CPUs, it has a total of '2' CPU time. Value '0' indicates no CPU limit.
  - Default: `0`; Range: min=0 max=8192
- **cpuunits** (`integer`, optional): CPU weight for a VM. Argument is used in the kernel fair scheduler. The larger the number is, the more CPU time this VM gets. Number is relative to the weights of all the other running VMs.

NOTE: You can disable fair-scheduler configuration by setting this to 0.
  - Default: `1024`; Range: min=0 max=500000
- **debug** (`boolean`, optional): Try to be more verbose. For now this only enables debug log-level on start.
  - Default: `0`
- **description** (`string`, optional): Container description. Only used on the configuration web interface.
- **digest** (`string`, required): SHA1 digest of configuration file. This can be used to prevent concurrent modifications.
- **features** (`string`, format: `{'force_rw_sys': {'default': 0, 'description': 'Mount /sys in unprivileged containers as `rw` instead of `mixed`. This can break networking under newer (>= v245) systemd-network use.', 'optional': 1, 'type': 'boolean'}, 'fuse': {'default': 0, 'description': "Allow using 'fuse' file systems in a container. Note that interactions between fuse and the freezer cgroup can potentially cause I/O deadlocks.", 'optional': 1, 'type': 'boolean'}, 'keyctl': {'default': 0, 'description': 'For unprivileged containers only: Allow the use of the keyctl() system call. This is required to use docker inside a container. By default unprivileged containers will see this system call as non-existent. This is mostly a workaround for systemd-networkd, as it will treat it as a fatal error when some keyctl() operations are denied by the kernel due to lacking permissions. Essentially, you can choose between running systemd-networkd or docker.', 'optional': 1, 'type': 'boolean'}, 'mknod': {'default': 0, 'description': 'Allow unprivileged containers to use mknod() to add certain device nodes. This requires a kernel with seccomp trap to user space support (5.3 or newer). This is experimental.', 'optional': 1, 'type': 'boolean'}, 'mount': {'description': "Allow mounting file systems of specific types. This should be a list of file system types as used with the mount command. Note that this can have negative effects on the container's security. With access to a loop device, mounting a file can circumvent the mknod permission of the devices cgroup, mounting an NFS file system can block the host's I/O completely and prevent it from rebooting, etc.", 'format_description': 'fstype;fstype;...', 'optional': 1, 'pattern': '(?^:[a-zA-Z0-9_; ]+)', 'type': 'string'}, 'nesting': {'default': 0, 'description': 'Allow nesting. Best used with unprivileged containers with additional id mapping. Note that this will expose procfs and sysfs contents of the host to the guest.', 'optional': 1, 'type': 'boolean'}}`, optional): Allow containers access to advanced features.
- **hookscript** (`string`, format: `pve-volume-id`, optional): Script that will be exectued during various steps in the containers lifetime.
- **hostname** (`string`, format: `dns-name`, optional): Set a host name for the container.
- **lock** (`string`, optional): Lock/unlock the VM.
  - Values: `backup`, `create`, `destroyed`, `disk`, `fstrim`, `migrate`, `mounted`, `rollback`, `snapshot`, `snapshot-delete`
- **lxc** (`array`, optional): Array of lxc low-level configurations ([[key1, value1], [key2, value2] ...]).
- **memory** (`integer`, optional): Amount of RAM for the VM in MB.
  - Default: `512`; Range: min=16
- **mp[n]** (`string`, format: `{'acl': {'description': 'Explicitly enable or disable ACL support.', 'optional': 1, 'type': 'boolean'}, 'backup': {'description': 'Whether to include the mount point in backups.', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Whether to include the mount point in backups (only used for volume mount points).'}, 'mountoptions': {'description': 'Extra mount options for rootfs/mps.', 'format_description': 'opt[;opt...]', 'optional': 1, 'pattern': '(?^:(?^:(noatime|nodev|nosuid|noexec))(;(?^:(noatime|nodev|nosuid|noexec)))*)', 'type': 'string'}, 'mp': {'description': 'Path to the mount point as seen from inside the container (must not contain symlinks).', 'format': 'pve-lxc-mp-string', 'format_description': 'Path', 'type': 'string', 'verbose_description': 'Path to the mount point as seen from inside the container.\n\nNOTE: Must not contain any symlinks for security reasons.'}, 'quota': {'description': 'Enable user quotas inside the container (not supported with zfs subvolumes)', 'optional': 1, 'type': 'boolean'}, 'replicate': {'default': 1, 'description': 'Will include this volume to a storage replica job.', 'optional': 1, 'type': 'boolean'}, 'ro': {'description': 'Read-only mount point', 'optional': 1, 'type': 'boolean'}, 'shared': {'default': 0, 'description': "Mark this non-volume mount point as available on multiple nodes (see 'nodes')", 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this non-volume mount point as available on all nodes.\n\nWARNING: This option does not share the mount point automatically, it assumes it is shared already!'}, 'size': {'description': 'Volume size (read only value).', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'default_key': 1, 'description': 'Volume, device or directory to mount into the container.', 'format': 'pve-lxc-mp-string', 'format_description': 'volume', 'type': 'string'}}`, optional): Use volume as container mount point.
- **nameserver** (`string`, format: `address-list`, optional): Sets DNS server IP address for a container. Create will automatically use the setting from the host if you neither set searchdomain nor nameserver.
- **net[n]** (`string`, format: `{'bridge': {'description': 'Bridge to attach the network device to.', 'format_description': 'bridge', 'optional': 1, 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'firewall': {'description': "Controls whether this interface's firewall rules should be used.", 'optional': 1, 'type': 'boolean'}, 'gw': {'description': 'Default gateway for IPv4 traffic.', 'format': 'ipv4', 'format_description': 'GatewayIPv4', 'optional': 1, 'type': 'string'}, 'gw6': {'description': 'Default gateway for IPv6 traffic.', 'format': 'ipv6', 'format_description': 'GatewayIPv6', 'optional': 1, 'type': 'string'}, 'hwaddr': {'description': 'The interface MAC address. This is dynamically allocated by default, but you can set that statically if needed, for example to always have the same link-local IPv6 address. (lxc.network.hwaddr)', 'format': 'mac-addr', 'format_description': 'XX:XX:XX:XX:XX:XX', 'optional': 1, 'type': 'string', 'verbose_description': 'A common MAC address with the I/G (Individual/Group) bit not set.'}, 'ip': {'description': 'IPv4 address in CIDR format.', 'format': 'pve-ipv4-config', 'format_description': '(IPv4/CIDR|dhcp|manual)', 'optional': 1, 'type': 'string'}, 'ip6': {'description': 'IPv6 address in CIDR format.', 'format': 'pve-ipv6-config', 'format_description': '(IPv6/CIDR|auto|dhcp|manual)', 'optional': 1, 'type': 'string'}, 'mtu': {'description': 'Maximum transfer unit of the interface. (lxc.network.mtu)', 'minimum': 64, 'optional': 1, 'type': 'integer'}, 'name': {'description': 'Name of the network device as seen from inside the container. (lxc.network.name)', 'format_description': 'string', 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'rate': {'description': 'Apply rate limiting to the interface', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'tag': {'description': 'VLAN tag for this interface.', 'maximum': 4094, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'trunks': {'description': 'VLAN ids to pass through the interface', 'format_description': 'vlanid[;vlanid...]', 'optional': 1, 'pattern': '(?^:\\d+(?:;\\d+)*)', 'type': 'string'}, 'type': {'description': 'Network interface type.', 'enum': ['veth'], 'optional': 1, 'type': 'string'}}`, optional): Specifies network interfaces for the container.
- **onboot** (`boolean`, optional): Specifies whether a VM will be started during system bootup.
  - Default: `0`
- **ostype** (`string`, optional): OS type. This is used to setup configuration inside the container, and corresponds to lxc setup scripts in /usr/share/lxc/config/<ostype>.common.conf. Value 'unmanaged' can be used to skip and OS specific setup.
  - Values: `debian`, `ubuntu`, `centos`, `fedora`, `opensuse`, `archlinux`, `alpine`, `gentoo`, `unmanaged`
- **protection** (`boolean`, optional): Sets the protection flag of the container. This will prevent the CT or CT's disk remove/update operation.
  - Default: `0`
- **rootfs** (`string`, format: `{'acl': {'description': 'Explicitly enable or disable ACL support.', 'optional': 1, 'type': 'boolean'}, 'mountoptions': {'description': 'Extra mount options for rootfs/mps.', 'format_description': 'opt[;opt...]', 'optional': 1, 'pattern': '(?^:(?^:(noatime|nodev|nosuid|noexec))(;(?^:(noatime|nodev|nosuid|noexec)))*)', 'type': 'string'}, 'quota': {'description': 'Enable user quotas inside the container (not supported with zfs subvolumes)', 'optional': 1, 'type': 'boolean'}, 'replicate': {'default': 1, 'description': 'Will include this volume to a storage replica job.', 'optional': 1, 'type': 'boolean'}, 'ro': {'description': 'Read-only mount point', 'optional': 1, 'type': 'boolean'}, 'shared': {'default': 0, 'description': "Mark this non-volume mount point as available on multiple nodes (see 'nodes')", 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this non-volume mount point as available on all nodes.\n\nWARNING: This option does not share the mount point automatically, it assumes it is shared already!'}, 'size': {'description': 'Volume size (read only value).', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'default_key': 1, 'description': 'Volume, device or directory to mount into the container.', 'format': 'pve-lxc-mp-string', 'format_description': 'volume', 'type': 'string'}}`, optional): Use volume as container root.
- **searchdomain** (`string`, format: `dns-name-list`, optional): Sets DNS search domains for a container. Create will automatically use the setting from the host if you neither set searchdomain nor nameserver.
- **startup** (`string`, format: `pve-startup-order`, optional): Startup and shutdown behavior. Order is a non-negative number defining the general startup order. Shutdown in done with reverse ordering. Additionally you can set the 'up' or 'down' delay in seconds, which specifies a delay to wait before the next VM is started or stopped.
- **swap** (`integer`, optional): Amount of SWAP for the VM in MB.
  - Default: `512`; Range: min=0
- **tags** (`string`, format: `pve-tag-list`, optional): Tags of the Container. This is only meta information.
- **template** (`boolean`, optional): Enable/disable Template.
  - Default: `0`
- **timezone** (`string`, format: `pve-ct-timezone`, optional): Time zone to use in the container. If option isn't set, then nothing will be done. Can be set to 'host' to match the host time zone, or an arbitrary time zone option from /usr/share/zoneinfo/zone.tab
- **tty** (`integer`, optional): Specify the number of tty available to the container
  - Default: `2`; Range: min=0 max=6
- **unprivileged** (`boolean`, optional): Makes the container run as unprivileged user. (Should not be modified manually.)
  - Default: `0`
- **unused[n]** (`string`, format: `{'volume': {'default_key': 1, 'description': 'The volume that is not used currently.', 'format': 'pve-volume-id', 'format_description': 'volume', 'type': 'string'}}`, optional): Reference to unused volumes. This is used internally, and should not be modified manually.

---

### PUT `/nodes/{node}/lxc/{vmid}/config`

**Set container options.**

**Permissions:** non-volume mount points in rootfs and mp[n] are restricted to root@pam

**Parameters:**

- **arch** (`string`, optional): OS architecture type.
  - Default: `amd64`; Values: `amd64`, `i386`, `arm64`, `armhf`
- **cmode** (`string`, optional): Console mode. By default, the console command tries to open a connection to one of the available tty devices. By setting cmode to 'console' it tries to attach to /dev/console instead. If you set cmode to 'shell', it simply invokes a shell inside the container (no login).
  - Default: `tty`; Values: `shell`, `console`, `tty`
- **console** (`boolean`, optional): Attach a console device (/dev/console) to the container.
  - Default: `1`
- **cores** (`integer`, optional): The number of cores assigned to the container. A container can use all available cores by default.
  - Range: min=1 max=8192
- **cpulimit** (`number`, optional): Limit of CPU usage.

NOTE: If the computer has 2 CPUs, it has a total of '2' CPU time. Value '0' indicates no CPU limit.
  - Default: `0`; Range: min=0 max=8192
- **cpuunits** (`integer`, optional): CPU weight for a VM. Argument is used in the kernel fair scheduler. The larger the number is, the more CPU time this VM gets. Number is relative to the weights of all the other running VMs.

NOTE: You can disable fair-scheduler configuration by setting this to 0.
  - Default: `1024`; Range: min=0 max=500000
- **debug** (`boolean`, optional): Try to be more verbose. For now this only enables debug log-level on start.
  - Default: `0`
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **description** (`string`, optional): Container description. Only used on the configuration web interface.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **features** (`string`, format: `{'force_rw_sys': {'default': 0, 'description': 'Mount /sys in unprivileged containers as `rw` instead of `mixed`. This can break networking under newer (>= v245) systemd-network use.', 'optional': 1, 'type': 'boolean'}, 'fuse': {'default': 0, 'description': "Allow using 'fuse' file systems in a container. Note that interactions between fuse and the freezer cgroup can potentially cause I/O deadlocks.", 'optional': 1, 'type': 'boolean'}, 'keyctl': {'default': 0, 'description': 'For unprivileged containers only: Allow the use of the keyctl() system call. This is required to use docker inside a container. By default unprivileged containers will see this system call as non-existent. This is mostly a workaround for systemd-networkd, as it will treat it as a fatal error when some keyctl() operations are denied by the kernel due to lacking permissions. Essentially, you can choose between running systemd-networkd or docker.', 'optional': 1, 'type': 'boolean'}, 'mknod': {'default': 0, 'description': 'Allow unprivileged containers to use mknod() to add certain device nodes. This requires a kernel with seccomp trap to user space support (5.3 or newer). This is experimental.', 'optional': 1, 'type': 'boolean'}, 'mount': {'description': "Allow mounting file systems of specific types. This should be a list of file system types as used with the mount command. Note that this can have negative effects on the container's security. With access to a loop device, mounting a file can circumvent the mknod permission of the devices cgroup, mounting an NFS file system can block the host's I/O completely and prevent it from rebooting, etc.", 'format_description': 'fstype;fstype;...', 'optional': 1, 'pattern': '(?^:[a-zA-Z0-9_; ]+)', 'type': 'string'}, 'nesting': {'default': 0, 'description': 'Allow nesting. Best used with unprivileged containers with additional id mapping. Note that this will expose procfs and sysfs contents of the host to the guest.', 'optional': 1, 'type': 'boolean'}}`, optional): Allow containers access to advanced features.
- **hookscript** (`string`, format: `pve-volume-id`, optional): Script that will be exectued during various steps in the containers lifetime.
- **hostname** (`string`, format: `dns-name`, optional): Set a host name for the container.
- **lock** (`string`, optional): Lock/unlock the VM.
  - Values: `backup`, `create`, `destroyed`, `disk`, `fstrim`, `migrate`, `mounted`, `rollback`, `snapshot`, `snapshot-delete`
- **memory** (`integer`, optional): Amount of RAM for the VM in MB.
  - Default: `512`; Range: min=16
- **mp[n]** (`string`, format: `{'acl': {'description': 'Explicitly enable or disable ACL support.', 'optional': 1, 'type': 'boolean'}, 'backup': {'description': 'Whether to include the mount point in backups.', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Whether to include the mount point in backups (only used for volume mount points).'}, 'mountoptions': {'description': 'Extra mount options for rootfs/mps.', 'format_description': 'opt[;opt...]', 'optional': 1, 'pattern': '(?^:(?^:(noatime|nodev|nosuid|noexec))(;(?^:(noatime|nodev|nosuid|noexec)))*)', 'type': 'string'}, 'mp': {'description': 'Path to the mount point as seen from inside the container (must not contain symlinks).', 'format': 'pve-lxc-mp-string', 'format_description': 'Path', 'type': 'string', 'verbose_description': 'Path to the mount point as seen from inside the container.\n\nNOTE: Must not contain any symlinks for security reasons.'}, 'quota': {'description': 'Enable user quotas inside the container (not supported with zfs subvolumes)', 'optional': 1, 'type': 'boolean'}, 'replicate': {'default': 1, 'description': 'Will include this volume to a storage replica job.', 'optional': 1, 'type': 'boolean'}, 'ro': {'description': 'Read-only mount point', 'optional': 1, 'type': 'boolean'}, 'shared': {'default': 0, 'description': "Mark this non-volume mount point as available on multiple nodes (see 'nodes')", 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this non-volume mount point as available on all nodes.\n\nWARNING: This option does not share the mount point automatically, it assumes it is shared already!'}, 'size': {'description': 'Volume size (read only value).', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'default_key': 1, 'description': 'Volume, device or directory to mount into the container.', 'format': 'pve-lxc-mp-string', 'format_description': 'volume', 'type': 'string'}}`, optional): Use volume as container mount point.
- **nameserver** (`string`, format: `address-list`, optional): Sets DNS server IP address for a container. Create will automatically use the setting from the host if you neither set searchdomain nor nameserver.
- **net[n]** (`string`, format: `{'bridge': {'description': 'Bridge to attach the network device to.', 'format_description': 'bridge', 'optional': 1, 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'firewall': {'description': "Controls whether this interface's firewall rules should be used.", 'optional': 1, 'type': 'boolean'}, 'gw': {'description': 'Default gateway for IPv4 traffic.', 'format': 'ipv4', 'format_description': 'GatewayIPv4', 'optional': 1, 'type': 'string'}, 'gw6': {'description': 'Default gateway for IPv6 traffic.', 'format': 'ipv6', 'format_description': 'GatewayIPv6', 'optional': 1, 'type': 'string'}, 'hwaddr': {'description': 'The interface MAC address. This is dynamically allocated by default, but you can set that statically if needed, for example to always have the same link-local IPv6 address. (lxc.network.hwaddr)', 'format': 'mac-addr', 'format_description': 'XX:XX:XX:XX:XX:XX', 'optional': 1, 'type': 'string', 'verbose_description': 'A common MAC address with the I/G (Individual/Group) bit not set.'}, 'ip': {'description': 'IPv4 address in CIDR format.', 'format': 'pve-ipv4-config', 'format_description': '(IPv4/CIDR|dhcp|manual)', 'optional': 1, 'type': 'string'}, 'ip6': {'description': 'IPv6 address in CIDR format.', 'format': 'pve-ipv6-config', 'format_description': '(IPv6/CIDR|auto|dhcp|manual)', 'optional': 1, 'type': 'string'}, 'mtu': {'description': 'Maximum transfer unit of the interface. (lxc.network.mtu)', 'minimum': 64, 'optional': 1, 'type': 'integer'}, 'name': {'description': 'Name of the network device as seen from inside the container. (lxc.network.name)', 'format_description': 'string', 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'rate': {'description': 'Apply rate limiting to the interface', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'tag': {'description': 'VLAN tag for this interface.', 'maximum': 4094, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'trunks': {'description': 'VLAN ids to pass through the interface', 'format_description': 'vlanid[;vlanid...]', 'optional': 1, 'pattern': '(?^:\\d+(?:;\\d+)*)', 'type': 'string'}, 'type': {'description': 'Network interface type.', 'enum': ['veth'], 'optional': 1, 'type': 'string'}}`, optional): Specifies network interfaces for the container.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **onboot** (`boolean`, optional): Specifies whether a VM will be started during system bootup.
  - Default: `0`
- **ostype** (`string`, optional): OS type. This is used to setup configuration inside the container, and corresponds to lxc setup scripts in /usr/share/lxc/config/<ostype>.common.conf. Value 'unmanaged' can be used to skip and OS specific setup.
  - Values: `debian`, `ubuntu`, `centos`, `fedora`, `opensuse`, `archlinux`, `alpine`, `gentoo`, `unmanaged`
- **protection** (`boolean`, optional): Sets the protection flag of the container. This will prevent the CT or CT's disk remove/update operation.
  - Default: `0`
- **revert** (`string`, format: `pve-configid-list`, optional): Revert a pending change.
- **rootfs** (`string`, format: `{'acl': {'description': 'Explicitly enable or disable ACL support.', 'optional': 1, 'type': 'boolean'}, 'mountoptions': {'description': 'Extra mount options for rootfs/mps.', 'format_description': 'opt[;opt...]', 'optional': 1, 'pattern': '(?^:(?^:(noatime|nodev|nosuid|noexec))(;(?^:(noatime|nodev|nosuid|noexec)))*)', 'type': 'string'}, 'quota': {'description': 'Enable user quotas inside the container (not supported with zfs subvolumes)', 'optional': 1, 'type': 'boolean'}, 'replicate': {'default': 1, 'description': 'Will include this volume to a storage replica job.', 'optional': 1, 'type': 'boolean'}, 'ro': {'description': 'Read-only mount point', 'optional': 1, 'type': 'boolean'}, 'shared': {'default': 0, 'description': "Mark this non-volume mount point as available on multiple nodes (see 'nodes')", 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this non-volume mount point as available on all nodes.\n\nWARNING: This option does not share the mount point automatically, it assumes it is shared already!'}, 'size': {'description': 'Volume size (read only value).', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'default_key': 1, 'description': 'Volume, device or directory to mount into the container.', 'format': 'pve-lxc-mp-string', 'format_description': 'volume', 'type': 'string'}}`, optional): Use volume as container root.
- **searchdomain** (`string`, format: `dns-name-list`, optional): Sets DNS search domains for a container. Create will automatically use the setting from the host if you neither set searchdomain nor nameserver.
- **startup** (`string`, format: `pve-startup-order`, optional): Startup and shutdown behavior. Order is a non-negative number defining the general startup order. Shutdown in done with reverse ordering. Additionally you can set the 'up' or 'down' delay in seconds, which specifies a delay to wait before the next VM is started or stopped.
- **swap** (`integer`, optional): Amount of SWAP for the VM in MB.
  - Default: `512`; Range: min=0
- **tags** (`string`, format: `pve-tag-list`, optional): Tags of the Container. This is only meta information.
- **template** (`boolean`, optional): Enable/disable Template.
  - Default: `0`
- **timezone** (`string`, format: `pve-ct-timezone`, optional): Time zone to use in the container. If option isn't set, then nothing will be done. Can be set to 'host' to match the host time zone, or an arbitrary time zone option from /usr/share/zoneinfo/zone.tab
- **tty** (`integer`, optional): Specify the number of tty available to the container
  - Default: `2`; Range: min=0 max=6
- **unprivileged** (`boolean`, optional): Makes the container run as unprivileged user. (Should not be modified manually.)
  - Default: `0`
- **unused[n]** (`string`, format: `{'volume': {'default_key': 1, 'description': 'The volume that is not used currently.', 'format': 'pve-volume-id', 'format_description': 'volume', 'type': 'string'}}`, optional): Reference to unused volumes. This is used internally, and should not be modified manually.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/status`

**Directory index**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### GET `/nodes/{node}/lxc/{vmid}/status/current`

**Get virtual machine status.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **cpus** (`number`, optional): Maximum usable CPUs.
- **ha** (`object`, required): HA manager service status.
- **lock** (`string`, optional): The current config lock, if any.
- **maxdisk** (`integer`, optional): Root disk size in bytes.
- **maxmem** (`integer`, optional): Maximum memory in bytes.
- **maxswap** (`integer`, optional): Maximum SWAP memory in bytes.
- **name** (`string`, optional): Container name.
- **status** (`string`, required): LXC Container status.
  - Values: `stopped`, `running`
- **tags** (`string`, optional): The current configured tags, if any.
- **uptime** (`integer`, optional): Uptime.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### POST `/nodes/{node}/lxc/{vmid}/status/start`

**Start the container.**

**Parameters:**

- **debug** (`boolean`, optional): If set, enables very verbose debug log-level on start.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/lxc/{vmid}/status/stop`

**Stop the container. This will abruptly stop all processes running in the container.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/lxc/{vmid}/status/shutdown`

**Shutdown the container. This will trigger a clean shutdown of the container, see lxc-stop(1) for details.**

**Parameters:**

- **forceStop** (`boolean`, optional): Make sure the Container stops.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **timeout** (`integer`, optional): Wait maximal timeout seconds.
  - Default: `60`; Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/lxc/{vmid}/status/suspend`

**Suspend the container.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/lxc/{vmid}/status/resume`

**Resume the container.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/lxc/{vmid}/status/reboot`

**Reboot the container by shutting it down, and starting it again. Applies pending changes.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **timeout** (`integer`, optional): Wait maximal timeout seconds for the shutdown.
  - Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/lxc/{vmid}/snapshot`

**List all snapshots.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/lxc/{vmid}/snapshot`

**Snapshot a container.**

**Parameters:**

- **description** (`string`, optional): A textual description or comment.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}`

****

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### DELETE `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}`

**Delete a LXC snapshot.**

**Parameters:**

- **force** (`boolean`, optional): For removal from config file, even if removing disk snapshots fails.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/rollback`

**Rollback LXC state to specified snapshot.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/config`

**Get snapshot configuration**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### PUT `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/config`

**Update snapshot metadata.**

**Parameters:**

- **description** (`string`, optional): A textual description or comment.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/firewall`

**Directory index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/rules`

**List rules.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/lxc/{vmid}/firewall/rules`

**Create new rule.**

**Parameters:**

- **action** (`string`, required): Rule action ('ACCEPT', 'DROP', 'REJECT') or security group name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **comment** (`string`, optional): Descriptive comment.
- **dest** (`string`, format: `pve-fw-addr-spec`, optional): Restrict packet destination address. This can refer to a single IP address, an IP set ('+ipsetname') or an IP alias definition. You can also specify an address range like '20.34.101.207-201.3.9.99', or a list of IP addresses and networks (entries are separated by comma). Please do not mix IPv4 and IPv6 addresses inside such lists.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **dport** (`string`, format: `pve-fw-dport-spec`, optional): Restrict TCP/UDP destination port. You can use service names or simple numbers (0-65535), as defined in '/etc/services'. Port ranges can be specified with '\d+:\d+', for example '80:85', and you can use comma separated list to match several ports or ranges.
- **enable** (`integer`, optional): Flag to enable/disable a rule.
  - Range: min=0
- **icmp-type** (`string`, format: `pve-fw-icmp-type-spec`, optional): Specify icmp-type. Only valid if proto equals 'icmp'.
- **iface** (`string`, format: `pve-iface`, optional): Network interface name. You have to use network configuration key names for VMs and containers ('net\d+'). Host related rules can use arbitrary strings.
- **log** (`string`, optional): Log level for firewall rule.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **macro** (`string`, optional): Use predefined standard macro.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0
- **proto** (`string`, format: `pve-fw-protocol-spec`, optional): IP protocol. You can use protocol names ('tcp'/'udp') or simple numbers, as defined in '/etc/protocols'.
- **source** (`string`, format: `pve-fw-addr-spec`, optional): Restrict packet source address. This can refer to a single IP address, an IP set ('+ipsetname') or an IP alias definition. You can also specify an address range like '20.34.101.207-201.3.9.99', or a list of IP addresses and networks (entries are separated by comma). Please do not mix IPv4 and IPv6 addresses inside such lists.
- **sport** (`string`, format: `pve-fw-sport-spec`, optional): Restrict TCP/UDP source port. You can use service names or simple numbers (0-65535), as defined in '/etc/services'. Port ranges can be specified with '\d+:\d+', for example '80:85', and you can use comma separated list to match several ports or ranges.
- **type** (`string`, required): Rule type.
  - Values: `in`, `out`, `group`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/rules/{pos}`

**Get single rule data.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **action** (`string`, required): No description
- **comment** (`string`, optional): No description
- **dest** (`string`, optional): No description
- **dport** (`string`, optional): No description
- **enable** (`integer`, optional): No description
- **icmp-type** (`string`, optional): No description
- **iface** (`string`, optional): No description
- **ipversion** (`integer`, optional): No description
- **log** (`string`, optional): Log level for firewall rule
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **macro** (`string`, optional): No description
- **pos** (`integer`, required): No description
- **proto** (`string`, optional): No description
- **source** (`string`, optional): No description
- **sport** (`string`, optional): No description
- **type** (`string`, required): No description

---

### PUT `/nodes/{node}/lxc/{vmid}/firewall/rules/{pos}`

**Modify rule data.**

**Parameters:**

- **action** (`string`, optional): Rule action ('ACCEPT', 'DROP', 'REJECT') or security group name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **comment** (`string`, optional): Descriptive comment.
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **dest** (`string`, format: `pve-fw-addr-spec`, optional): Restrict packet destination address. This can refer to a single IP address, an IP set ('+ipsetname') or an IP alias definition. You can also specify an address range like '20.34.101.207-201.3.9.99', or a list of IP addresses and networks (entries are separated by comma). Please do not mix IPv4 and IPv6 addresses inside such lists.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **dport** (`string`, format: `pve-fw-dport-spec`, optional): Restrict TCP/UDP destination port. You can use service names or simple numbers (0-65535), as defined in '/etc/services'. Port ranges can be specified with '\d+:\d+', for example '80:85', and you can use comma separated list to match several ports or ranges.
- **enable** (`integer`, optional): Flag to enable/disable a rule.
  - Range: min=0
- **icmp-type** (`string`, format: `pve-fw-icmp-type-spec`, optional): Specify icmp-type. Only valid if proto equals 'icmp'.
- **iface** (`string`, format: `pve-iface`, optional): Network interface name. You have to use network configuration key names for VMs and containers ('net\d+'). Host related rules can use arbitrary strings.
- **log** (`string`, optional): Log level for firewall rule.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **macro** (`string`, optional): Use predefined standard macro.
- **moveto** (`integer`, optional): Move rule to new position <moveto>. Other arguments are ignored.
  - Range: min=0
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0
- **proto** (`string`, format: `pve-fw-protocol-spec`, optional): IP protocol. You can use protocol names ('tcp'/'udp') or simple numbers, as defined in '/etc/protocols'.
- **source** (`string`, format: `pve-fw-addr-spec`, optional): Restrict packet source address. This can refer to a single IP address, an IP set ('+ipsetname') or an IP alias definition. You can also specify an address range like '20.34.101.207-201.3.9.99', or a list of IP addresses and networks (entries are separated by comma). Please do not mix IPv4 and IPv6 addresses inside such lists.
- **sport** (`string`, format: `pve-fw-sport-spec`, optional): Restrict TCP/UDP source port. You can use service names or simple numbers (0-65535), as defined in '/etc/services'. Port ranges can be specified with '\d+:\d+', for example '80:85', and you can use comma separated list to match several ports or ranges.
- **type** (`string`, optional): Rule type.
  - Values: `in`, `out`, `group`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### DELETE `/nodes/{node}/lxc/{vmid}/firewall/rules/{pos}`

**Delete rule.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/aliases`

**List aliases**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/lxc/{vmid}/firewall/aliases`

**Create IP or Network Alias.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDR`, required): Network/IP specification in CIDR format.
- **comment** (`string`, optional): No description
- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/aliases/{name}`

**Read alias.**

**Parameters:**

- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### PUT `/nodes/{node}/lxc/{vmid}/firewall/aliases/{name}`

**Update IP or Network alias.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDR`, required): Network/IP specification in CIDR format.
- **comment** (`string`, optional): No description
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **rename** (`string`, optional): Rename an existing alias.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### DELETE `/nodes/{node}/lxc/{vmid}/firewall/aliases/{name}`

**Remove IP or Network alias.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/ipset`

**List IPSets**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/lxc/{vmid}/firewall/ipset`

**Create new IPSet**

**Parameters:**

- **comment** (`string`, optional): No description
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **rename** (`string`, optional): Rename an existing IPSet. You can set 'rename' to the same value as 'name' to update the 'comment' of an existing IPSet.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}`

**List IPSet content**

**Parameters:**

- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}`

**Add IP or Network to IPSet.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDRorAlias`, required): Network/IP specification in CIDR format.
- **comment** (`string`, optional): No description
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **nomatch** (`boolean`, optional): No description
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### DELETE `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}`

**Delete IPSet**

**Parameters:**

- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}/{cidr}`

**Read IP or Network settings from IPSet.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDRorAlias`, required): Network/IP specification in CIDR format.
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### PUT `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}/{cidr}`

**Update IP or Network settings**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDRorAlias`, required): Network/IP specification in CIDR format.
- **comment** (`string`, optional): No description
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **nomatch** (`boolean`, optional): No description
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### DELETE `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}/{cidr}`

**Remove IP or Network from IPSet.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDRorAlias`, required): Network/IP specification in CIDR format.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/options`

**Get VM firewall options.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **dhcp** (`boolean`, optional): Enable DHCP.
  - Default: `0`
- **enable** (`boolean`, optional): Enable/disable firewall rules.
  - Default: `0`
- **ipfilter** (`boolean`, optional): Enable default IP filters. This is equivalent to adding an empty ipfilter-net<id> ipset for every interface. Such ipsets implicitly contain sane default restrictions such as restricting IPv6 link local addresses to the one derived from the interface's MAC address. For containers the configured IP addresses will be implicitly added.
- **log_level_in** (`string`, optional): Log level for incoming traffic.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **log_level_out** (`string`, optional): Log level for outgoing traffic.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **macfilter** (`boolean`, optional): Enable/disable MAC address filter.
  - Default: `0`
- **ndp** (`boolean`, optional): Enable NDP (Neighbor Discovery Protocol).
  - Default: `0`
- **policy_in** (`string`, optional): Input policy.
  - Values: `ACCEPT`, `REJECT`, `DROP`
- **policy_out** (`string`, optional): Output policy.
  - Values: `ACCEPT`, `REJECT`, `DROP`
- **radv** (`boolean`, optional): Allow sending Router Advertisement.

---

### PUT `/nodes/{node}/lxc/{vmid}/firewall/options`

**Set Firewall options.**

**Parameters:**

- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **dhcp** (`boolean`, optional): Enable DHCP.
  - Default: `0`
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **enable** (`boolean`, optional): Enable/disable firewall rules.
  - Default: `0`
- **ipfilter** (`boolean`, optional): Enable default IP filters. This is equivalent to adding an empty ipfilter-net<id> ipset for every interface. Such ipsets implicitly contain sane default restrictions such as restricting IPv6 link local addresses to the one derived from the interface's MAC address. For containers the configured IP addresses will be implicitly added.
- **log_level_in** (`string`, optional): Log level for incoming traffic.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **log_level_out** (`string`, optional): Log level for outgoing traffic.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **macfilter** (`boolean`, optional): Enable/disable MAC address filter.
  - Default: `0`
- **ndp** (`boolean`, optional): Enable NDP (Neighbor Discovery Protocol).
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **policy_in** (`string`, optional): Input policy.
  - Values: `ACCEPT`, `REJECT`, `DROP`
- **policy_out** (`string`, optional): Output policy.
  - Values: `ACCEPT`, `REJECT`, `DROP`
- **radv** (`boolean`, optional): Allow sending Router Advertisement.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/log`

**Read firewall log**

**Parameters:**

- **limit** (`integer`, optional): No description
  - Range: min=0
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **start** (`integer`, optional): No description
  - Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### GET `/nodes/{node}/lxc/{vmid}/firewall/refs`

**Lists possible IPSet/Alias reference which are allowed in source/dest properties.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **type** (`string`, optional): Only list references of specified type.
  - Values: `alias`, `ipset`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### GET `/nodes/{node}/lxc/{vmid}/rrd`

**Read VM RRD statistics (returns PNG)**

**Parameters:**

- **cf** (`string`, optional): The RRD consolidation function
  - Values: `AVERAGE`, `MAX`
- **ds** (`string`, format: `pve-configid-list`, required): The list of datasources you want to display.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **timeframe** (`string`, required): Specify the time frame you are interested in.
  - Values: `hour`, `day`, `week`, `month`, `year`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **filename** (`string`, required): No description

---

### GET `/nodes/{node}/lxc/{vmid}/rrddata`

**Read VM RRD statistics**

**Parameters:**

- **cf** (`string`, optional): The RRD consolidation function
  - Values: `AVERAGE`, `MAX`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **timeframe** (`string`, required): Specify the time frame you are interested in.
  - Values: `hour`, `day`, `week`, `month`, `year`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/lxc/{vmid}/vncproxy`

**Creates a TCP VNC proxy connections.**

**Parameters:**

- **height** (`integer`, optional): sets the height of the console in pixels.
  - Range: min=16 max=2160
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1
- **websocket** (`boolean`, optional): use websocket instead of standard VNC.
- **width** (`integer`, optional): sets the width of the console in pixels.
  - Range: min=16 max=4096

**Returns:** `object`

- **cert** (`string`, required): No description
- **port** (`integer`, required): No description
- **ticket** (`string`, required): No description
- **upid** (`string`, required): No description
- **user** (`string`, required): No description

---

### POST `/nodes/{node}/lxc/{vmid}/termproxy`

**Creates a TCP proxy connection.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **port** (`integer`, required): No description
- **ticket** (`string`, required): No description
- **upid** (`string`, required): No description
- **user** (`string`, required): No description

---

### GET `/nodes/{node}/lxc/{vmid}/vncwebsocket`

**Opens a weksocket for VNC traffic.**

**Permissions:** You also need to pass a valid ticket (vncticket).

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **port** (`integer`, required): Port number returned by previous vncproxy call.
  - Range: min=5900 max=5999
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1
- **vncticket** (`string`, required): Ticket from previous call to vncproxy.

**Returns:** `object`

- **port** (`string`, required): No description

---

### POST `/nodes/{node}/lxc/{vmid}/spiceproxy`

**Returns a SPICE configuration to connect to the CT.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **proxy** (`string`, format: `address`, optional): SPICE proxy server. This can be used by the client to specify the proxy server. All nodes in a cluster runs 'spiceproxy', so it is up to the client to choose one. By default, we return the node where the VM is currently running. As reasonable setting is to use same node you use to connect to the API (This is window.location.hostname for the JS GUI).
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **host** (`string`, required): No description
- **password** (`string`, required): No description
- **proxy** (`string`, required): No description
- **tls-port** (`integer`, required): No description
- **type** (`string`, required): No description

---

### POST `/nodes/{node}/lxc/{vmid}/migrate`

**Migrate the container to another node. Creates a new migration task.**

**Parameters:**

- **bwlimit** (`number`, optional): Override I/O bandwidth limit (in KiB/s).
  - Default: `migrate limit from datacenter or storage config`; Range: min=0
- **force** (`boolean`, optional): Force migration despite local bind / device mounts. NOTE: deprecated, use 'shared' property of mount point instead.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **online** (`boolean`, optional): Use online/live migration.
- **restart** (`boolean`, optional): Use restart migration
- **target** (`string`, format: `pve-node`, required): Target node.
- **timeout** (`integer`, optional): Timeout in seconds for shutdown for restart migration
  - Default: `180`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/lxc/{vmid}/feature`

**Check if feature for virtual machine is available.**

**Parameters:**

- **feature** (`string`, required): Feature to check.
  - Values: `snapshot`, `clone`, `copy`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, optional): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **hasFeature** (`boolean`, required): No description

---

### POST `/nodes/{node}/lxc/{vmid}/template`

**Create a Template.**

**Permissions:** You need 'VM.Allocate' permissions on /vms/{vmid}

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### POST `/nodes/{node}/lxc/{vmid}/clone`

**Create a container clone/copy**

**Permissions:** You need 'VM.Clone' permissions on /vms/{vmid}, and 'VM.Allocate' permissions on /vms/{newid} (or on the VM pool /pool/{pool}). You also need 'Datastore.AllocateSpace' on any used storage.

**Parameters:**

- **bwlimit** (`number`, optional): Override I/O bandwidth limit (in KiB/s).
  - Default: `clone limit from datacenter or storage config`; Range: min=0
- **description** (`string`, optional): Description for the new CT.
- **full** (`boolean`, optional): Create a full copy of all disks. This is always done when you clone a normal CT. For CT templates, we try to create a linked clone by default.
- **hostname** (`string`, format: `dns-name`, optional): Set a hostname for the new CT.
- **newid** (`integer`, format: `pve-vmid`, required): VMID for the clone.
  - Range: min=1
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pool** (`string`, format: `pve-poolid`, optional): Add the new CT to the specified pool.
- **snapname** (`string`, format: `pve-configid`, optional): The name of the snapshot.
- **storage** (`string`, format: `pve-storage-id`, optional): Target storage for full clone.
- **target** (`string`, format: `pve-node`, optional): Target node. Only allowed if the original VM is on shared storage.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### PUT `/nodes/{node}/lxc/{vmid}/resize`

**Resize a container mount point.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **disk** (`string`, required): The disk you want to resize.
  - Values: `rootfs`, `mp0`, `mp1`, `mp2`, `mp3`, `mp4`, `mp5`, `mp6`, `mp7`, `mp8`, `mp9`, `mp10`, `mp11`, `mp12`, `mp13`, `mp14`, `mp15`, `mp16`, `mp17`, `mp18`, `mp19`, `mp20`, `mp21`, `mp22`, `mp23`, `mp24`, `mp25`, `mp26`, `mp27`, `mp28`, `mp29`, `mp30`, `mp31`, `mp32`, `mp33`, `mp34`, `mp35`, `mp36`, `mp37`, `mp38`, `mp39`, `mp40`, `mp41`, `mp42`, `mp43`, `mp44`, `mp45`, `mp46`, `mp47`, `mp48`, `mp49`, `mp50`, `mp51`, `mp52`, `mp53`, `mp54`, `mp55`, `mp56`, `mp57`, `mp58`, `mp59`, `mp60`, `mp61`, `mp62`, `mp63`, `mp64`, `mp65`, `mp66`, `mp67`, `mp68`, `mp69`, `mp70`, `mp71`, `mp72`, `mp73`, `mp74`, `mp75`, `mp76`, `mp77`, `mp78`, `mp79`, `mp80`, `mp81`, `mp82`, `mp83`, `mp84`, `mp85`, `mp86`, `mp87`, `mp88`, `mp89`, `mp90`, `mp91`, `mp92`, `mp93`, `mp94`, `mp95`, `mp96`, `mp97`, `mp98`, `mp99`, `mp100`, `mp101`, `mp102`, `mp103`, `mp104`, `mp105`, `mp106`, `mp107`, `mp108`, `mp109`, `mp110`, `mp111`, `mp112`, `mp113`, `mp114`, `mp115`, `mp116`, `mp117`, `mp118`, `mp119`, `mp120`, `mp121`, `mp122`, `mp123`, `mp124`, `mp125`, `mp126`, `mp127`, `mp128`, `mp129`, `mp130`, `mp131`, `mp132`, `mp133`, `mp134`, `mp135`, `mp136`, `mp137`, `mp138`, `mp139`, `mp140`, `mp141`, `mp142`, `mp143`, `mp144`, `mp145`, `mp146`, `mp147`, `mp148`, `mp149`, `mp150`, `mp151`, `mp152`, `mp153`, `mp154`, `mp155`, `mp156`, `mp157`, `mp158`, `mp159`, `mp160`, `mp161`, `mp162`, `mp163`, `mp164`, `mp165`, `mp166`, `mp167`, `mp168`, `mp169`, `mp170`, `mp171`, `mp172`, `mp173`, `mp174`, `mp175`, `mp176`, `mp177`, `mp178`, `mp179`, `mp180`, `mp181`, `mp182`, `mp183`, `mp184`, `mp185`, `mp186`, `mp187`, `mp188`, `mp189`, `mp190`, `mp191`, `mp192`, `mp193`, `mp194`, `mp195`, `mp196`, `mp197`, `mp198`, `mp199`, `mp200`, `mp201`, `mp202`, `mp203`, `mp204`, `mp205`, `mp206`, `mp207`, `mp208`, `mp209`, `mp210`, `mp211`, `mp212`, `mp213`, `mp214`, `mp215`, `mp216`, `mp217`, `mp218`, `mp219`, `mp220`, `mp221`, `mp222`, `mp223`, `mp224`, `mp225`, `mp226`, `mp227`, `mp228`, `mp229`, `mp230`, `mp231`, `mp232`, `mp233`, `mp234`, `mp235`, `mp236`, `mp237`, `mp238`, `mp239`, `mp240`, `mp241`, `mp242`, `mp243`, `mp244`, `mp245`, `mp246`, `mp247`, `mp248`, `mp249`, `mp250`, `mp251`, `mp252`, `mp253`, `mp254`, `mp255`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **size** (`string`, required): The new size. With the '+' sign the value is added to the actual size of the volume and without it, the value is taken as an absolute one. Shrinking disk size is not supported.
  - Pattern: `\+?\d+(\.\d+)?[KMGT]?`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/lxc/{vmid}/move_volume`

**Move a rootfs-/mp-volume to a different storage**

**Permissions:** You need 'VM.Config.Disk' permissions on /vms/{vmid}, and 'Datastore.AllocateSpace' permissions on the storage.

**Parameters:**

- **bwlimit** (`number`, optional): Override I/O bandwidth limit (in KiB/s).
  - Default: `clone limit from datacenter or storage config`; Range: min=0
- **delete** (`boolean`, optional): Delete the original volume after successful copy. By default the original is kept as an unused volume entry.
  - Default: `0`
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, required): Target Storage.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1
- **volume** (`string`, required): Volume which will be moved.
  - Values: `rootfs`, `mp0`, `mp1`, `mp2`, `mp3`, `mp4`, `mp5`, `mp6`, `mp7`, `mp8`, `mp9`, `mp10`, `mp11`, `mp12`, `mp13`, `mp14`, `mp15`, `mp16`, `mp17`, `mp18`, `mp19`, `mp20`, `mp21`, `mp22`, `mp23`, `mp24`, `mp25`, `mp26`, `mp27`, `mp28`, `mp29`, `mp30`, `mp31`, `mp32`, `mp33`, `mp34`, `mp35`, `mp36`, `mp37`, `mp38`, `mp39`, `mp40`, `mp41`, `mp42`, `mp43`, `mp44`, `mp45`, `mp46`, `mp47`, `mp48`, `mp49`, `mp50`, `mp51`, `mp52`, `mp53`, `mp54`, `mp55`, `mp56`, `mp57`, `mp58`, `mp59`, `mp60`, `mp61`, `mp62`, `mp63`, `mp64`, `mp65`, `mp66`, `mp67`, `mp68`, `mp69`, `mp70`, `mp71`, `mp72`, `mp73`, `mp74`, `mp75`, `mp76`, `mp77`, `mp78`, `mp79`, `mp80`, `mp81`, `mp82`, `mp83`, `mp84`, `mp85`, `mp86`, `mp87`, `mp88`, `mp89`, `mp90`, `mp91`, `mp92`, `mp93`, `mp94`, `mp95`, `mp96`, `mp97`, `mp98`, `mp99`, `mp100`, `mp101`, `mp102`, `mp103`, `mp104`, `mp105`, `mp106`, `mp107`, `mp108`, `mp109`, `mp110`, `mp111`, `mp112`, `mp113`, `mp114`, `mp115`, `mp116`, `mp117`, `mp118`, `mp119`, `mp120`, `mp121`, `mp122`, `mp123`, `mp124`, `mp125`, `mp126`, `mp127`, `mp128`, `mp129`, `mp130`, `mp131`, `mp132`, `mp133`, `mp134`, `mp135`, `mp136`, `mp137`, `mp138`, `mp139`, `mp140`, `mp141`, `mp142`, `mp143`, `mp144`, `mp145`, `mp146`, `mp147`, `mp148`, `mp149`, `mp150`, `mp151`, `mp152`, `mp153`, `mp154`, `mp155`, `mp156`, `mp157`, `mp158`, `mp159`, `mp160`, `mp161`, `mp162`, `mp163`, `mp164`, `mp165`, `mp166`, `mp167`, `mp168`, `mp169`, `mp170`, `mp171`, `mp172`, `mp173`, `mp174`, `mp175`, `mp176`, `mp177`, `mp178`, `mp179`, `mp180`, `mp181`, `mp182`, `mp183`, `mp184`, `mp185`, `mp186`, `mp187`, `mp188`, `mp189`, `mp190`, `mp191`, `mp192`, `mp193`, `mp194`, `mp195`, `mp196`, `mp197`, `mp198`, `mp199`, `mp200`, `mp201`, `mp202`, `mp203`, `mp204`, `mp205`, `mp206`, `mp207`, `mp208`, `mp209`, `mp210`, `mp211`, `mp212`, `mp213`, `mp214`, `mp215`, `mp216`, `mp217`, `mp218`, `mp219`, `mp220`, `mp221`, `mp222`, `mp223`, `mp224`, `mp225`, `mp226`, `mp227`, `mp228`, `mp229`, `mp230`, `mp231`, `mp232`, `mp233`, `mp234`, `mp235`, `mp236`, `mp237`, `mp238`, `mp239`, `mp240`, `mp241`, `mp242`, `mp243`, `mp244`, `mp245`, `mp246`, `mp247`, `mp248`, `mp249`, `mp250`, `mp251`, `mp252`, `mp253`, `mp254`, `mp255`

**Returns:** `string`

---

### GET `/nodes/{node}/lxc/{vmid}/pending`

**Get container configuration, including pending changes.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---
