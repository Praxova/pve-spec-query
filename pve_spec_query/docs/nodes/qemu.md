# /nodes/{node}/qemu

### GET `/nodes/{node}/qemu`

**Virtual machine index (per node).**

**Permissions:** Only list VMs where you have VM.Audit permissons on /vms/<vmid>.

**Parameters:**

- **full** (`boolean`, optional): Determine the full status of active VMs.
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/qemu`

**Create or restore a virtual machine.**

**Permissions:** You need 'VM.Allocate' permissions on /vms/{vmid} or on the VM pool /pool/{pool}. For restore (option 'archive'), it is enough if the user has 'VM.Backup' permission and the VM already exists. If you create disks you need 'Datastore.AllocateSpace' on any used storage.

**Parameters:**

- **acpi** (`boolean`, optional): Enable/disable ACPI.
  - Default: `1`
- **agent** (`string`, format: `{'enabled': {'default': 0, 'default_key': 1, 'description': 'Enable/disable Qemu GuestAgent.', 'type': 'boolean'}, 'fstrim_cloned_disks': {'default': 0, 'description': 'Run fstrim after cloning/moving a disk.', 'optional': 1, 'type': 'boolean'}, 'type': {'default': 'virtio', 'description': 'Select the agent type', 'enum': ['virtio', 'isa'], 'optional': 1, 'type': 'string'}}`, optional): Enable/disable Qemu GuestAgent and its properties.
- **arch** (`string`, optional): Virtual processor architecture. Defaults to the host.
  - Values: `x86_64`, `aarch64`
- **archive** (`string`, optional): The backup archive. Either the file system path to a .tar or .vma file (use '-' to pipe data from stdin) or a proxmox storage backup volume identifier.
- **args** (`string`, optional): Arbitrary arguments passed to kvm.
- **audio0** (`string`, format: `{'device': {'description': 'Configure an audio device.', 'enum': ['ich9-intel-hda', 'intel-hda', 'AC97'], 'type': 'string'}, 'driver': {'default': 'spice', 'description': 'Driver backend for the audio device.', 'enum': ['spice'], 'optional': 1, 'type': 'string'}}`, optional): Configure a audio device, useful in combination with QXL/Spice.
- **autostart** (`boolean`, optional): Automatic restart after crash (currently ignored).
  - Default: `0`
- **balloon** (`integer`, optional): Amount of target RAM for the VM in MB. Using zero disables the ballon driver.
  - Range: min=0
- **bios** (`string`, optional): Select BIOS implementation.
  - Default: `seabios`; Values: `seabios`, `ovmf`
- **boot** (`string`, format: `pve-qm-boot`, optional): Specify guest boot order. Use with 'order=', usage with no key or 'legacy=' is deprecated.
- **bootdisk** (`string`, format: `pve-qm-bootdisk`, optional): Enable booting from specified disk. Deprecated: Use 'boot: order=foo;bar' instead.
  - Pattern: `(ide|sata|scsi|virtio)\d+`
- **bwlimit** (`integer`, optional): Override I/O bandwidth limit (in KiB/s).
  - Default: `restore limit from datacenter or storage config`; Range: min=0
- **cdrom** (`string`, format: `pve-qm-ide`, optional): This is an alias for option -ide2
- **cicustom** (`string`, format: `pve-qm-cicustom`, optional): cloud-init: Specify custom files to replace the automatically generated ones at start.
- **cipassword** (`string`, optional): cloud-init: Password to assign the user. Using this is generally not recommended. Use ssh keys instead. Also note that older cloud-init versions do not support hashed passwords.
- **citype** (`string`, optional): Specifies the cloud-init configuration format. The default depends on the configured operating system type (`ostype`. We use the `nocloud` format for Linux, and `configdrive2` for windows.
  - Values: `configdrive2`, `nocloud`
- **ciuser** (`string`, optional): cloud-init: User name to change ssh keys and password for instead of the image's configured default user.
- **cores** (`integer`, optional): The number of cores per socket.
  - Default: `1`; Range: min=1
- **cpu** (`string`, format: `pve-vm-cpu-conf`, optional): Emulated CPU type.
- **cpulimit** (`number`, optional): Limit of CPU usage.
  - Default: `0`; Range: min=0 max=128
- **cpuunits** (`integer`, optional): CPU weight for a VM.
  - Default: `1024`; Range: min=2 max=262144
- **description** (`string`, optional): Description for the VM. Only used on the configuration web interface. This is saved as comment inside the configuration file.
- **efidisk0** (`string`, format: `{'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}}`, optional): Configure a Disk for storing EFI vars
- **force** (`boolean`, optional): Allow to overwrite existing VM.
- **freeze** (`boolean`, optional): Freeze CPU at startup (use 'c' monitor command to start execution).
- **hookscript** (`string`, format: `pve-volume-id`, optional): Script that will be executed during various steps in the vms lifetime.
- **hostpci[n]** (`string`, format: `pve-qm-hostpci`, optional): Map host PCI devices into guest.
- **hotplug** (`string`, format: `pve-hotplug-features`, optional): Selectively enable hotplug features. This is a comma separated list of hotplug features: 'network', 'disk', 'cpu', 'memory' and 'usb'. Use '0' to disable hotplug completely. Value '1' is an alias for the default 'network,disk,usb'.
  - Default: `network,disk,usb`
- **hugepages** (`string`, optional): Enable/disable hugepages memory.
  - Values: `any`, `2`, `1024`
- **ide[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'model': {'description': "The drive's reported model name, url-encoded, up to 40 bytes long.", 'format': 'urlencoded', 'format_description': 'model', 'maxLength': 120, 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as IDE hard disk or CD-ROM (n is 0 to 3).
- **ipconfig[n]** (`string`, format: `pve-qm-ipconfig`, optional): cloud-init: Specify IP addresses and gateways for the corresponding interface.

IP addresses use CIDR notation, gateways are optional but need an IP of the same type specified.

The special string 'dhcp' can be used for IP addresses to use DHCP, in which case no explicit
gateway should be provided.
For IPv6 the special string 'auto' can be used to use stateless autoconfiguration.

If cloud-init is enabled and neither an IPv4 nor an IPv6 address is specified, it defaults to using
dhcp on IPv4.

- **ivshmem** (`string`, format: `{'name': {'description': "The name of the file. Will be prefixed with 'pve-shm-'. Default is the VMID. Will be deleted when the VM is stopped.", 'format_description': 'string', 'optional': 1, 'pattern': '[a-zA-Z0-9\\-]+', 'type': 'string'}, 'size': {'description': 'The size of the file in MB.', 'minimum': 1, 'type': 'integer'}}`, optional): Inter-VM shared memory. Useful for direct communication between VMs, or to the host.
- **keephugepages** (`boolean`, optional): Use together with hugepages. If enabled, hugepages will not not be deleted after VM shutdown and can be used for subsequent starts.
  - Default: `0`
- **keyboard** (`string`, optional): Keybord layout for vnc server. Default is read from the '/etc/pve/datacenter.cfg' configuration file.It should not be necessary to set it.
  - Values: `de`, `de-ch`, `da`, `en-gb`, `en-us`, `es`, `fi`, `fr`, `fr-be`, `fr-ca`, `fr-ch`, `hu`, `is`, `it`, `ja`, `lt`, `mk`, `nl`, `no`, `pl`, `pt`, `pt-br`, `sv`, `sl`, `tr`
- **kvm** (`boolean`, optional): Enable/disable KVM hardware virtualization.
  - Default: `1`
- **localtime** (`boolean`, optional): Set the real time clock to local time. This is enabled by default if ostype indicates a Microsoft OS.
- **lock** (`string`, optional): Lock/unlock the VM.
  - Values: `backup`, `clone`, `create`, `migrate`, `rollback`, `snapshot`, `snapshot-delete`, `suspending`, `suspended`
- **machine** (`string`, optional): Specifies the Qemu machine type.
  - Pattern: `(pc|pc(-i440fx)?-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|q35|pc-q35-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|virt(?:-\d+(\.\d+)+)?(\+pve\d+)?)`
- **memory** (`integer`, optional): Amount of RAM for the VM in MB. This is the maximum available memory when you use the balloon device.
  - Default: `512`; Range: min=16
- **migrate_downtime** (`number`, optional): Set maximum tolerated downtime (in seconds) for migrations.
  - Default: `0.1`; Range: min=0
- **migrate_speed** (`integer`, optional): Set maximum speed (in MB/s) for migrations. Value 0 is no limit.
  - Default: `0`; Range: min=0
- **name** (`string`, format: `dns-name`, optional): Set a name for the VM. Only used on the configuration web interface.
- **nameserver** (`string`, format: `address-list`, optional): cloud-init: Sets DNS server IP address for a container. Create will'
	    .' automatically use the setting from the host if neither searchdomain nor nameserver'
	    .' are set.
- **net[n]** (`string`, format: `{'bridge': {'description': "Bridge to attach the network device to. The Proxmox VE standard bridge\nis called 'vmbr0'.\n\nIf you do not specify a bridge, we create a kvm user (NATed) network\ndevice, which provides DHCP and DNS services. The following addresses\nare used:\n\n 10.0.2.2   Gateway\n 10.0.2.3   DNS Server\n 10.0.2.4   SMB Server\n\nThe DHCP server assign addresses to the guest starting from 10.0.2.15.\n", 'format_description': 'bridge', 'optional': 1, 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'e1000': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82540em': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82544gc': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82545em': {'alias': 'macaddr', 'keyAlias': 'model'}, 'firewall': {'description': 'Whether this interface should be protected by the firewall.', 'optional': 1, 'type': 'boolean'}, 'i82551': {'alias': 'macaddr', 'keyAlias': 'model'}, 'i82557b': {'alias': 'macaddr', 'keyAlias': 'model'}, 'i82559er': {'alias': 'macaddr', 'keyAlias': 'model'}, 'link_down': {'description': 'Whether this interface should be disconnected (like pulling the plug).', 'optional': 1, 'type': 'boolean'}, 'macaddr': {'description': 'MAC address. That address must be unique withing your network. This is automatically generated if not specified.', 'format': 'mac-addr', 'format_description': 'XX:XX:XX:XX:XX:XX', 'optional': 1, 'type': 'string', 'verbose_description': 'A common MAC address with the I/G (Individual/Group) bit not set.'}, 'model': {'default_key': 1, 'description': "Network Card Model. The 'virtio' model provides the best performance with very low CPU overhead. If your guest does not support this driver, it is usually best to use 'e1000'.", 'enum': ['rtl8139', 'ne2k_pci', 'e1000', 'pcnet', 'virtio', 'ne2k_isa', 'i82551', 'i82557b', 'i82559er', 'vmxnet3', 'e1000-82540em', 'e1000-82544gc', 'e1000-82545em'], 'type': 'string'}, 'mtu': {'description': "Force MTU, for VirtIO only. Set to '1' to use the bridge MTU", 'maximum': 65520, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'ne2k_isa': {'alias': 'macaddr', 'keyAlias': 'model'}, 'ne2k_pci': {'alias': 'macaddr', 'keyAlias': 'model'}, 'pcnet': {'alias': 'macaddr', 'keyAlias': 'model'}, 'queues': {'description': 'Number of packet queues to be used on the device.', 'maximum': 16, 'minimum': 0, 'optional': 1, 'type': 'integer'}, 'rate': {'description': 'Rate limit in mbps (megabytes per second) as floating point number.', 'minimum': 0, 'optional': 1, 'type': 'number'}, 'rtl8139': {'alias': 'macaddr', 'keyAlias': 'model'}, 'tag': {'description': 'VLAN tag to apply to packets on this interface.', 'maximum': 4094, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'trunks': {'description': 'VLAN trunks to pass through this interface.', 'format_description': 'vlanid[;vlanid...]', 'optional': 1, 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'virtio': {'alias': 'macaddr', 'keyAlias': 'model'}, 'vmxnet3': {'alias': 'macaddr', 'keyAlias': 'model'}}`, optional): Specify network devices.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **numa** (`boolean`, optional): Enable/disable NUMA.
  - Default: `0`
- **numa[n]** (`string`, format: `{'cpus': {'description': 'CPUs accessing this NUMA node.', 'format_description': 'id[-id];...', 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'hostnodes': {'description': 'Host NUMA nodes to use.', 'format_description': 'id[-id];...', 'optional': 1, 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'memory': {'description': 'Amount of memory this NUMA node provides.', 'optional': 1, 'type': 'number'}, 'policy': {'description': 'NUMA allocation policy.', 'enum': ['preferred', 'bind', 'interleave'], 'optional': 1, 'type': 'string'}}`, optional): NUMA topology.
- **onboot** (`boolean`, optional): Specifies whether a VM will be started during system bootup.
  - Default: `0`
- **ostype** (`string`, optional): Specify guest operating system.
  - Values: `other`, `wxp`, `w2k`, `w2k3`, `w2k8`, `wvista`, `win7`, `win8`, `win10`, `l24`, `l26`, `solaris`
- **parallel[n]** (`string`, optional): Map host parallel devices (n is 0 to 2).
  - Pattern: `/dev/parport\d+|/dev/usb/lp\d+`
- **pool** (`string`, format: `pve-poolid`, optional): Add the VM to the specified pool.
- **protection** (`boolean`, optional): Sets the protection flag of the VM. This will disable the remove VM and remove disk operations.
  - Default: `0`
- **reboot** (`boolean`, optional): Allow reboot. If set to '0' the VM exit on reboot.
  - Default: `1`
- **rng0** (`string`, format: `{'max_bytes': {'default': 1024, 'description': "Maximum bytes of entropy injected into the guest every 'period' milliseconds. Prefer a lower value when using /dev/random as source. Use 0 to disable limiting (potentially dangerous!).", 'optional': 1, 'type': 'integer'}, 'period': {'default': 1000, 'description': "Every 'period' milliseconds the entropy-injection quota is reset, allowing the guest to retrieve another 'max_bytes' of entropy.", 'optional': 1, 'type': 'integer'}, 'source': {'default_key': 1, 'description': "The file on the host to gather entropy from. In most cases /dev/urandom should be preferred over /dev/random to avoid entropy-starvation issues on the host. Using urandom does *not* decrease security in any meaningful way, as it's still seeded from real entropy, and the bytes provided will most likely be mixed with real entropy on the guest as well. /dev/hwrng can be used to pass through a hardware RNG from the host.", 'enum': ['/dev/urandom', '/dev/random', '/dev/hwrng'], 'type': 'string'}}`, optional): Configure a VirtIO-based Random Number Generator.
- **sata[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as SATA hard disk or CD-ROM (n is 0 to 5).
- **scsi[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iothread': {'description': 'Whether to use iothreads for this drive', 'optional': 1, 'type': 'boolean'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'queues': {'description': 'Number of queues.', 'minimum': 2, 'optional': 1, 'type': 'integer'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'scsiblock': {'default': 0, 'description': 'whether to use scsi-block for full passthrough of host block device\n\nWARNING: can lead to I/O errors in combination with low memory or high memory fragmentation on host', 'optional': 1, 'type': 'boolean'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as SCSI hard disk or CD-ROM (n is 0 to 30).
- **scsihw** (`string`, optional): SCSI controller model
  - Default: `lsi`; Values: `lsi`, `lsi53c810`, `virtio-scsi-pci`, `virtio-scsi-single`, `megasas`, `pvscsi`
- **searchdomain** (`string`, optional): cloud-init: Sets DNS search domains for a container. Create will'
	    .' automatically use the setting from the host if neither searchdomain nor nameserver'
	    .' are set.
- **serial[n]** (`string`, optional): Create a serial device inside the VM (n is 0 to 3)
  - Pattern: `(/dev/.+|socket)`
- **shares** (`integer`, optional): Amount of memory shares for auto-ballooning. The larger the number is, the more memory this VM gets. Number is relative to weights of all other running VMs. Using zero disables auto-ballooning. Auto-ballooning is done by pvestatd.
  - Default: `1000`; Range: min=0 max=50000
- **smbios1** (`string`, format: `pve-qm-smbios1`, optional): Specify SMBIOS type 1 fields.
- **smp** (`integer`, optional): The number of CPUs. Please use option -sockets instead.
  - Default: `1`; Range: min=1
- **sockets** (`integer`, optional): The number of CPU sockets.
  - Default: `1`; Range: min=1
- **spice_enhancements** (`string`, format: `{'foldersharing': {'default': '0', 'description': 'Enable folder sharing via SPICE. Needs Spice-WebDAV daemon installed in the VM.', 'optional': 1, 'type': 'boolean'}, 'videostreaming': {'default': 'off', 'description': 'Enable video streaming. Uses compression for detected video streams.', 'enum': ['off', 'all', 'filter'], 'optional': 1, 'type': 'string'}}`, optional): Configure additional enhancements for SPICE.
- **sshkeys** (`string`, format: `urlencoded`, optional): cloud-init: Setup public SSH keys (one key per line, OpenSSH format).
- **start** (`boolean`, optional): Start VM after it was created successfully.
  - Default: `0`
- **startdate** (`string`, optional): Set the initial date of the real time clock. Valid format for date are:'now' or '2006-06-17T16:01:21' or '2006-06-17'.
  - Default: `now`; Pattern: `(now|\d{4}-\d{1,2}-\d{1,2}(T\d{1,2}:\d{1,2}:\d{1,2})?)`
- **startup** (`string`, format: `pve-startup-order`, optional): Startup and shutdown behavior. Order is a non-negative number defining the general startup order. Shutdown in done with reverse ordering. Additionally you can set the 'up' or 'down' delay in seconds, which specifies a delay to wait before the next VM is started or stopped.
- **storage** (`string`, format: `pve-storage-id`, optional): Default storage.
- **tablet** (`boolean`, optional): Enable/disable the USB tablet device.
  - Default: `1`
- **tags** (`string`, format: `pve-tag-list`, optional): Tags of the VM. This is only meta information.
- **tdf** (`boolean`, optional): Enable/disable time drift fix.
  - Default: `0`
- **template** (`boolean`, optional): Enable/disable Template.
  - Default: `0`
- **unique** (`boolean`, optional): Assign a unique random ethernet address.
- **unused[n]** (`string`, format: `{'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id', 'format_description': 'volume', 'type': 'string'}, 'volume': {'alias': 'file'}}`, optional): Reference to unused volumes. This is used internally, and should not be modified manually.
- **usb[n]** (`string`, format: `{'host': {'default_key': 1, 'description': "The Host USB device or port or the value 'spice'. HOSTUSBDEVICE syntax is:\n\n 'bus-port(.port)*' (decimal numbers) or\n 'vendor_id:product_id' (hexadeciaml numbers) or\n 'spice'\n\nYou can use the 'lsusb -t' command to list existing usb devices.\n\nNOTE: This option allows direct access to host hardware. So it is no longer possible to migrate such\nmachines - use with special care.\n\nThe value 'spice' can be used to add a usb redirection devices for spice.\n", 'format': 'pve-qm-usb-device', 'format_description': 'HOSTUSBDEVICE|spice', 'type': 'string'}, 'usb3': {'default': 0, 'description': 'Specifies whether if given host option is a USB3 device or port.', 'optional': 1, 'type': 'boolean'}}`, optional): Configure an USB device (n is 0 to 4).
- **vcpus** (`integer`, optional): Number of hotplugged vcpus.
  - Default: `0`; Range: min=1
- **vga** (`string`, format: `{'memory': {'description': 'Sets the VGA memory (in MiB). Has no effect with serial display.', 'maximum': 512, 'minimum': 4, 'optional': 1, 'type': 'integer'}, 'type': {'default': 'std', 'default_key': 1, 'description': 'Select the VGA type.', 'enum': ['cirrus', 'qxl', 'qxl2', 'qxl3', 'qxl4', 'none', 'serial0', 'serial1', 'serial2', 'serial3', 'std', 'virtio', 'vmware'], 'optional': 1, 'type': 'string'}}`, optional): Configure the VGA hardware.
- **virtio[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iothread': {'description': 'Whether to use iothreads for this drive', 'optional': 1, 'type': 'boolean'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}}`, optional): Use volume as VIRTIO hard disk (n is 0 to 15).
- **vmgenid** (`string`, optional): Set VM Generation ID. Use '1' to autogenerate on create or update, pass '0' to disable explicitly.
  - Default: `1 (autogenerated)`; Pattern: `(?:[a-fA-F0-9]{8}(?:-[a-fA-F0-9]{4}){3}-[a-fA-F0-9]{12}|[01])`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1
- **vmstatestorage** (`string`, format: `pve-storage-id`, optional): Default storage for VM state volumes/files.
- **watchdog** (`string`, format: `pve-qm-watchdog`, optional): Create a virtual hardware watchdog device.

**Returns:** `string`

---

### GET `/nodes/{node}/qemu/{vmid}`

**Directory index**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### DELETE `/nodes/{node}/qemu/{vmid}`

**Destroy the vm (also delete all used/owned volumes).**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **purge** (`boolean`, optional): Remove vmid from backup cron jobs.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/qemu/{vmid}/firewall`

**Directory index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### GET `/nodes/{node}/qemu/{vmid}/firewall/rules`

**List rules.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/qemu/{vmid}/firewall/rules`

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

### GET `/nodes/{node}/qemu/{vmid}/firewall/rules/{pos}`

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

### PUT `/nodes/{node}/qemu/{vmid}/firewall/rules/{pos}`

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

### DELETE `/nodes/{node}/qemu/{vmid}/firewall/rules/{pos}`

**Delete rule.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/qemu/{vmid}/firewall/aliases`

**List aliases**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/qemu/{vmid}/firewall/aliases`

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

### GET `/nodes/{node}/qemu/{vmid}/firewall/aliases/{name}`

**Read alias.**

**Parameters:**

- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### PUT `/nodes/{node}/qemu/{vmid}/firewall/aliases/{name}`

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

### DELETE `/nodes/{node}/qemu/{vmid}/firewall/aliases/{name}`

**Remove IP or Network alias.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/qemu/{vmid}/firewall/ipset`

**List IPSets**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/qemu/{vmid}/firewall/ipset`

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

### GET `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}`

**List IPSet content**

**Parameters:**

- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}`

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

### DELETE `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}`

**Delete IPSet**

**Parameters:**

- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}/{cidr}`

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

### PUT `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}/{cidr}`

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

### DELETE `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}/{cidr}`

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

### GET `/nodes/{node}/qemu/{vmid}/firewall/options`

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

### PUT `/nodes/{node}/qemu/{vmid}/firewall/options`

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

### GET `/nodes/{node}/qemu/{vmid}/firewall/log`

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

### GET `/nodes/{node}/qemu/{vmid}/firewall/refs`

**Lists possible IPSet/Alias reference which are allowed in source/dest properties.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **type** (`string`, optional): Only list references of specified type.
  - Values: `alias`, `ipset`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### GET `/nodes/{node}/qemu/{vmid}/agent`

**Qemu Agent command index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/qemu/{vmid}/agent`

**Execute Qemu Guest Agent commands.**

**Parameters:**

- **command** (`string`, required): The QGA command.
  - Values: `fsfreeze-freeze`, `fsfreeze-status`, `fsfreeze-thaw`, `fstrim`, `get-fsinfo`, `get-host-name`, `get-memory-block-info`, `get-memory-blocks`, `get-osinfo`, `get-time`, `get-timezone`, `get-users`, `get-vcpus`, `info`, `network-get-interfaces`, `ping`, `shutdown`, `suspend-disk`, `suspend-hybrid`, `suspend-ram`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/fsfreeze-freeze`

**Execute fsfreeze-freeze.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/fsfreeze-status`

**Execute fsfreeze-status.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/fsfreeze-thaw`

**Execute fsfreeze-thaw.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/fstrim`

**Execute fstrim.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/get-fsinfo`

**Execute get-fsinfo.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/get-host-name`

**Execute get-host-name.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/get-memory-block-info`

**Execute get-memory-block-info.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/get-memory-blocks`

**Execute get-memory-blocks.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/get-osinfo`

**Execute get-osinfo.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/get-time`

**Execute get-time.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/get-timezone`

**Execute get-timezone.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/get-users`

**Execute get-users.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/get-vcpus`

**Execute get-vcpus.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/info`

**Execute info.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### GET `/nodes/{node}/qemu/{vmid}/agent/network-get-interfaces`

**Execute network-get-interfaces.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/ping`

**Execute ping.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/shutdown`

**Execute shutdown.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/suspend-disk`

**Execute suspend-disk.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/suspend-hybrid`

**Execute suspend-hybrid.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/suspend-ram`

**Execute suspend-ram.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/set-user-password`

**Sets the password for the given user to the given password**

**Parameters:**

- **crypted** (`boolean`, optional): set to 1 if the password has already been passed through crypt()
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **password** (`string`, required): The new password.
- **username** (`string`, required): The user to set the password for.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### POST `/nodes/{node}/qemu/{vmid}/agent/exec`

**Executes the given command in the vm via the guest-agent and returns an object with the pid.**

**Parameters:**

- **command** (`string`, format: `string-alist`, optional): The command as a list of program + arguments
- **input-data** (`string`, optional): Data to pass as 'input-data' to the guest. Usually treated as STDIN to 'command'.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **pid** (`integer`, required): The PID of the process started by the guest-agent.

---

### GET `/nodes/{node}/qemu/{vmid}/agent/exec-status`

**Gets the status of the given pid started by the guest-agent**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pid** (`integer`, required): The PID to query
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **err-data** (`string`, optional): stderr of the process
- **err-truncated** (`boolean`, optional): true if stderr was not fully captured
- **exitcode** (`integer`, optional): process exit code if it was normally terminated.
- **exited** (`boolean`, required): Tells if the given command has exited yet.
- **out-data** (`string`, optional): stdout of the process
- **out-truncated** (`boolean`, optional): true if stdout was not fully captured
- **signal** (`integer`, optional): signal number or exception code if the process was abnormally terminated.

---

### GET `/nodes/{node}/qemu/{vmid}/agent/file-read`

**Reads the given file via guest agent. Is limited to 16777216 bytes.**

**Parameters:**

- **file** (`string`, required): The path to the file
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **content** (`string`, required): The content of the file, maximum 16777216
- **truncated** (`boolean`, optional): If set to 1, the output is truncated and not complete

---

### POST `/nodes/{node}/qemu/{vmid}/agent/file-write`

**Writes the given file via guest agent.**

**Parameters:**

- **content** (`string`, required): The content to write into the file.
- **file** (`string`, required): The path to the file.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/qemu/{vmid}/rrd`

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

### GET `/nodes/{node}/qemu/{vmid}/rrddata`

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

### GET `/nodes/{node}/qemu/{vmid}/config`

**Get the virtual machine configuration with pending configuration changes applied. Set the 'current' parameter to get the current configuration instead.**

**Parameters:**

- **current** (`boolean`, optional): Get current values (instead of pending values).
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapshot** (`string`, format: `pve-configid`, optional): Fetch config values from given snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **acpi** (`boolean`, optional): Enable/disable ACPI.
  - Default: `1`
- **agent** (`string`, format: `{'enabled': {'default': 0, 'default_key': 1, 'description': 'Enable/disable Qemu GuestAgent.', 'type': 'boolean'}, 'fstrim_cloned_disks': {'default': 0, 'description': 'Run fstrim after cloning/moving a disk.', 'optional': 1, 'type': 'boolean'}, 'type': {'default': 'virtio', 'description': 'Select the agent type', 'enum': ['virtio', 'isa'], 'optional': 1, 'type': 'string'}}`, optional): Enable/disable Qemu GuestAgent and its properties.
- **arch** (`string`, optional): Virtual processor architecture. Defaults to the host.
  - Values: `x86_64`, `aarch64`
- **args** (`string`, optional): Arbitrary arguments passed to kvm.
- **audio0** (`string`, format: `{'device': {'description': 'Configure an audio device.', 'enum': ['ich9-intel-hda', 'intel-hda', 'AC97'], 'type': 'string'}, 'driver': {'default': 'spice', 'description': 'Driver backend for the audio device.', 'enum': ['spice'], 'optional': 1, 'type': 'string'}}`, optional): Configure a audio device, useful in combination with QXL/Spice.
- **autostart** (`boolean`, optional): Automatic restart after crash (currently ignored).
  - Default: `0`
- **balloon** (`integer`, optional): Amount of target RAM for the VM in MB. Using zero disables the ballon driver.
  - Range: min=0
- **bios** (`string`, optional): Select BIOS implementation.
  - Default: `seabios`; Values: `seabios`, `ovmf`
- **boot** (`string`, format: `pve-qm-boot`, optional): Specify guest boot order. Use with 'order=', usage with no key or 'legacy=' is deprecated.
- **bootdisk** (`string`, format: `pve-qm-bootdisk`, optional): Enable booting from specified disk. Deprecated: Use 'boot: order=foo;bar' instead.
  - Pattern: `(ide|sata|scsi|virtio)\d+`
- **cdrom** (`string`, format: `pve-qm-ide`, optional): This is an alias for option -ide2
- **cicustom** (`string`, format: `pve-qm-cicustom`, optional): cloud-init: Specify custom files to replace the automatically generated ones at start.
- **cipassword** (`string`, optional): cloud-init: Password to assign the user. Using this is generally not recommended. Use ssh keys instead. Also note that older cloud-init versions do not support hashed passwords.
- **citype** (`string`, optional): Specifies the cloud-init configuration format. The default depends on the configured operating system type (`ostype`. We use the `nocloud` format for Linux, and `configdrive2` for windows.
  - Values: `configdrive2`, `nocloud`
- **ciuser** (`string`, optional): cloud-init: User name to change ssh keys and password for instead of the image's configured default user.
- **cores** (`integer`, optional): The number of cores per socket.
  - Default: `1`; Range: min=1
- **cpu** (`string`, format: `pve-vm-cpu-conf`, optional): Emulated CPU type.
- **cpulimit** (`number`, optional): Limit of CPU usage.
  - Default: `0`; Range: min=0 max=128
- **cpuunits** (`integer`, optional): CPU weight for a VM.
  - Default: `1024`; Range: min=2 max=262144
- **description** (`string`, optional): Description for the VM. Only used on the configuration web interface. This is saved as comment inside the configuration file.
- **digest** (`string`, required): SHA1 digest of configuration file. This can be used to prevent concurrent modifications.
- **efidisk0** (`string`, format: `{'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}}`, optional): Configure a Disk for storing EFI vars
- **freeze** (`boolean`, optional): Freeze CPU at startup (use 'c' monitor command to start execution).
- **hookscript** (`string`, format: `pve-volume-id`, optional): Script that will be executed during various steps in the vms lifetime.
- **hostpci[n]** (`string`, format: `pve-qm-hostpci`, optional): Map host PCI devices into guest.
- **hotplug** (`string`, format: `pve-hotplug-features`, optional): Selectively enable hotplug features. This is a comma separated list of hotplug features: 'network', 'disk', 'cpu', 'memory' and 'usb'. Use '0' to disable hotplug completely. Value '1' is an alias for the default 'network,disk,usb'.
  - Default: `network,disk,usb`
- **hugepages** (`string`, optional): Enable/disable hugepages memory.
  - Values: `any`, `2`, `1024`
- **ide[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'model': {'description': "The drive's reported model name, url-encoded, up to 40 bytes long.", 'format': 'urlencoded', 'format_description': 'model', 'maxLength': 120, 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as IDE hard disk or CD-ROM (n is 0 to 3).
- **ipconfig[n]** (`string`, format: `pve-qm-ipconfig`, optional): cloud-init: Specify IP addresses and gateways for the corresponding interface.

IP addresses use CIDR notation, gateways are optional but need an IP of the same type specified.

The special string 'dhcp' can be used for IP addresses to use DHCP, in which case no explicit
gateway should be provided.
For IPv6 the special string 'auto' can be used to use stateless autoconfiguration.

If cloud-init is enabled and neither an IPv4 nor an IPv6 address is specified, it defaults to using
dhcp on IPv4.

- **ivshmem** (`string`, format: `{'name': {'description': "The name of the file. Will be prefixed with 'pve-shm-'. Default is the VMID. Will be deleted when the VM is stopped.", 'format_description': 'string', 'optional': 1, 'pattern': '[a-zA-Z0-9\\-]+', 'type': 'string'}, 'size': {'description': 'The size of the file in MB.', 'minimum': 1, 'type': 'integer'}}`, optional): Inter-VM shared memory. Useful for direct communication between VMs, or to the host.
- **keephugepages** (`boolean`, optional): Use together with hugepages. If enabled, hugepages will not not be deleted after VM shutdown and can be used for subsequent starts.
  - Default: `0`
- **keyboard** (`string`, optional): Keybord layout for vnc server. Default is read from the '/etc/pve/datacenter.cfg' configuration file.It should not be necessary to set it.
  - Values: `de`, `de-ch`, `da`, `en-gb`, `en-us`, `es`, `fi`, `fr`, `fr-be`, `fr-ca`, `fr-ch`, `hu`, `is`, `it`, `ja`, `lt`, `mk`, `nl`, `no`, `pl`, `pt`, `pt-br`, `sv`, `sl`, `tr`
- **kvm** (`boolean`, optional): Enable/disable KVM hardware virtualization.
  - Default: `1`
- **localtime** (`boolean`, optional): Set the real time clock to local time. This is enabled by default if ostype indicates a Microsoft OS.
- **lock** (`string`, optional): Lock/unlock the VM.
  - Values: `backup`, `clone`, `create`, `migrate`, `rollback`, `snapshot`, `snapshot-delete`, `suspending`, `suspended`
- **machine** (`string`, optional): Specifies the Qemu machine type.
  - Pattern: `(pc|pc(-i440fx)?-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|q35|pc-q35-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|virt(?:-\d+(\.\d+)+)?(\+pve\d+)?)`
- **memory** (`integer`, optional): Amount of RAM for the VM in MB. This is the maximum available memory when you use the balloon device.
  - Default: `512`; Range: min=16
- **migrate_downtime** (`number`, optional): Set maximum tolerated downtime (in seconds) for migrations.
  - Default: `0.1`; Range: min=0
- **migrate_speed** (`integer`, optional): Set maximum speed (in MB/s) for migrations. Value 0 is no limit.
  - Default: `0`; Range: min=0
- **name** (`string`, format: `dns-name`, optional): Set a name for the VM. Only used on the configuration web interface.
- **nameserver** (`string`, format: `address-list`, optional): cloud-init: Sets DNS server IP address for a container. Create will'
	    .' automatically use the setting from the host if neither searchdomain nor nameserver'
	    .' are set.
- **net[n]** (`string`, format: `{'bridge': {'description': "Bridge to attach the network device to. The Proxmox VE standard bridge\nis called 'vmbr0'.\n\nIf you do not specify a bridge, we create a kvm user (NATed) network\ndevice, which provides DHCP and DNS services. The following addresses\nare used:\n\n 10.0.2.2   Gateway\n 10.0.2.3   DNS Server\n 10.0.2.4   SMB Server\n\nThe DHCP server assign addresses to the guest starting from 10.0.2.15.\n", 'format_description': 'bridge', 'optional': 1, 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'e1000': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82540em': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82544gc': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82545em': {'alias': 'macaddr', 'keyAlias': 'model'}, 'firewall': {'description': 'Whether this interface should be protected by the firewall.', 'optional': 1, 'type': 'boolean'}, 'i82551': {'alias': 'macaddr', 'keyAlias': 'model'}, 'i82557b': {'alias': 'macaddr', 'keyAlias': 'model'}, 'i82559er': {'alias': 'macaddr', 'keyAlias': 'model'}, 'link_down': {'description': 'Whether this interface should be disconnected (like pulling the plug).', 'optional': 1, 'type': 'boolean'}, 'macaddr': {'description': 'MAC address. That address must be unique withing your network. This is automatically generated if not specified.', 'format': 'mac-addr', 'format_description': 'XX:XX:XX:XX:XX:XX', 'optional': 1, 'type': 'string', 'verbose_description': 'A common MAC address with the I/G (Individual/Group) bit not set.'}, 'model': {'default_key': 1, 'description': "Network Card Model. The 'virtio' model provides the best performance with very low CPU overhead. If your guest does not support this driver, it is usually best to use 'e1000'.", 'enum': ['rtl8139', 'ne2k_pci', 'e1000', 'pcnet', 'virtio', 'ne2k_isa', 'i82551', 'i82557b', 'i82559er', 'vmxnet3', 'e1000-82540em', 'e1000-82544gc', 'e1000-82545em'], 'type': 'string'}, 'mtu': {'description': "Force MTU, for VirtIO only. Set to '1' to use the bridge MTU", 'maximum': 65520, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'ne2k_isa': {'alias': 'macaddr', 'keyAlias': 'model'}, 'ne2k_pci': {'alias': 'macaddr', 'keyAlias': 'model'}, 'pcnet': {'alias': 'macaddr', 'keyAlias': 'model'}, 'queues': {'description': 'Number of packet queues to be used on the device.', 'maximum': 16, 'minimum': 0, 'optional': 1, 'type': 'integer'}, 'rate': {'description': 'Rate limit in mbps (megabytes per second) as floating point number.', 'minimum': 0, 'optional': 1, 'type': 'number'}, 'rtl8139': {'alias': 'macaddr', 'keyAlias': 'model'}, 'tag': {'description': 'VLAN tag to apply to packets on this interface.', 'maximum': 4094, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'trunks': {'description': 'VLAN trunks to pass through this interface.', 'format_description': 'vlanid[;vlanid...]', 'optional': 1, 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'virtio': {'alias': 'macaddr', 'keyAlias': 'model'}, 'vmxnet3': {'alias': 'macaddr', 'keyAlias': 'model'}}`, optional): Specify network devices.
- **numa** (`boolean`, optional): Enable/disable NUMA.
  - Default: `0`
- **numa[n]** (`string`, format: `{'cpus': {'description': 'CPUs accessing this NUMA node.', 'format_description': 'id[-id];...', 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'hostnodes': {'description': 'Host NUMA nodes to use.', 'format_description': 'id[-id];...', 'optional': 1, 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'memory': {'description': 'Amount of memory this NUMA node provides.', 'optional': 1, 'type': 'number'}, 'policy': {'description': 'NUMA allocation policy.', 'enum': ['preferred', 'bind', 'interleave'], 'optional': 1, 'type': 'string'}}`, optional): NUMA topology.
- **onboot** (`boolean`, optional): Specifies whether a VM will be started during system bootup.
  - Default: `0`
- **ostype** (`string`, optional): Specify guest operating system.
  - Values: `other`, `wxp`, `w2k`, `w2k3`, `w2k8`, `wvista`, `win7`, `win8`, `win10`, `l24`, `l26`, `solaris`
- **parallel[n]** (`string`, optional): Map host parallel devices (n is 0 to 2).
  - Pattern: `/dev/parport\d+|/dev/usb/lp\d+`
- **protection** (`boolean`, optional): Sets the protection flag of the VM. This will disable the remove VM and remove disk operations.
  - Default: `0`
- **reboot** (`boolean`, optional): Allow reboot. If set to '0' the VM exit on reboot.
  - Default: `1`
- **rng0** (`string`, format: `{'max_bytes': {'default': 1024, 'description': "Maximum bytes of entropy injected into the guest every 'period' milliseconds. Prefer a lower value when using /dev/random as source. Use 0 to disable limiting (potentially dangerous!).", 'optional': 1, 'type': 'integer'}, 'period': {'default': 1000, 'description': "Every 'period' milliseconds the entropy-injection quota is reset, allowing the guest to retrieve another 'max_bytes' of entropy.", 'optional': 1, 'type': 'integer'}, 'source': {'default_key': 1, 'description': "The file on the host to gather entropy from. In most cases /dev/urandom should be preferred over /dev/random to avoid entropy-starvation issues on the host. Using urandom does *not* decrease security in any meaningful way, as it's still seeded from real entropy, and the bytes provided will most likely be mixed with real entropy on the guest as well. /dev/hwrng can be used to pass through a hardware RNG from the host.", 'enum': ['/dev/urandom', '/dev/random', '/dev/hwrng'], 'type': 'string'}}`, optional): Configure a VirtIO-based Random Number Generator.
- **sata[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as SATA hard disk or CD-ROM (n is 0 to 5).
- **scsi[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iothread': {'description': 'Whether to use iothreads for this drive', 'optional': 1, 'type': 'boolean'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'queues': {'description': 'Number of queues.', 'minimum': 2, 'optional': 1, 'type': 'integer'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'scsiblock': {'default': 0, 'description': 'whether to use scsi-block for full passthrough of host block device\n\nWARNING: can lead to I/O errors in combination with low memory or high memory fragmentation on host', 'optional': 1, 'type': 'boolean'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as SCSI hard disk or CD-ROM (n is 0 to 30).
- **scsihw** (`string`, optional): SCSI controller model
  - Default: `lsi`; Values: `lsi`, `lsi53c810`, `virtio-scsi-pci`, `virtio-scsi-single`, `megasas`, `pvscsi`
- **searchdomain** (`string`, optional): cloud-init: Sets DNS search domains for a container. Create will'
	    .' automatically use the setting from the host if neither searchdomain nor nameserver'
	    .' are set.
- **serial[n]** (`string`, optional): Create a serial device inside the VM (n is 0 to 3)
  - Pattern: `(/dev/.+|socket)`
- **shares** (`integer`, optional): Amount of memory shares for auto-ballooning. The larger the number is, the more memory this VM gets. Number is relative to weights of all other running VMs. Using zero disables auto-ballooning. Auto-ballooning is done by pvestatd.
  - Default: `1000`; Range: min=0 max=50000
- **smbios1** (`string`, format: `pve-qm-smbios1`, optional): Specify SMBIOS type 1 fields.
- **smp** (`integer`, optional): The number of CPUs. Please use option -sockets instead.
  - Default: `1`; Range: min=1
- **sockets** (`integer`, optional): The number of CPU sockets.
  - Default: `1`; Range: min=1
- **spice_enhancements** (`string`, format: `{'foldersharing': {'default': '0', 'description': 'Enable folder sharing via SPICE. Needs Spice-WebDAV daemon installed in the VM.', 'optional': 1, 'type': 'boolean'}, 'videostreaming': {'default': 'off', 'description': 'Enable video streaming. Uses compression for detected video streams.', 'enum': ['off', 'all', 'filter'], 'optional': 1, 'type': 'string'}}`, optional): Configure additional enhancements for SPICE.
- **sshkeys** (`string`, format: `urlencoded`, optional): cloud-init: Setup public SSH keys (one key per line, OpenSSH format).
- **startdate** (`string`, optional): Set the initial date of the real time clock. Valid format for date are:'now' or '2006-06-17T16:01:21' or '2006-06-17'.
  - Default: `now`; Pattern: `(now|\d{4}-\d{1,2}-\d{1,2}(T\d{1,2}:\d{1,2}:\d{1,2})?)`
- **startup** (`string`, format: `pve-startup-order`, optional): Startup and shutdown behavior. Order is a non-negative number defining the general startup order. Shutdown in done with reverse ordering. Additionally you can set the 'up' or 'down' delay in seconds, which specifies a delay to wait before the next VM is started or stopped.
- **tablet** (`boolean`, optional): Enable/disable the USB tablet device.
  - Default: `1`
- **tags** (`string`, format: `pve-tag-list`, optional): Tags of the VM. This is only meta information.
- **tdf** (`boolean`, optional): Enable/disable time drift fix.
  - Default: `0`
- **template** (`boolean`, optional): Enable/disable Template.
  - Default: `0`
- **unused[n]** (`string`, format: `{'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id', 'format_description': 'volume', 'type': 'string'}, 'volume': {'alias': 'file'}}`, optional): Reference to unused volumes. This is used internally, and should not be modified manually.
- **usb[n]** (`string`, format: `{'host': {'default_key': 1, 'description': "The Host USB device or port or the value 'spice'. HOSTUSBDEVICE syntax is:\n\n 'bus-port(.port)*' (decimal numbers) or\n 'vendor_id:product_id' (hexadeciaml numbers) or\n 'spice'\n\nYou can use the 'lsusb -t' command to list existing usb devices.\n\nNOTE: This option allows direct access to host hardware. So it is no longer possible to migrate such\nmachines - use with special care.\n\nThe value 'spice' can be used to add a usb redirection devices for spice.\n", 'format': 'pve-qm-usb-device', 'format_description': 'HOSTUSBDEVICE|spice', 'type': 'string'}, 'usb3': {'default': 0, 'description': 'Specifies whether if given host option is a USB3 device or port.', 'optional': 1, 'type': 'boolean'}}`, optional): Configure an USB device (n is 0 to 4).
- **vcpus** (`integer`, optional): Number of hotplugged vcpus.
  - Default: `0`; Range: min=1
- **vga** (`string`, format: `{'memory': {'description': 'Sets the VGA memory (in MiB). Has no effect with serial display.', 'maximum': 512, 'minimum': 4, 'optional': 1, 'type': 'integer'}, 'type': {'default': 'std', 'default_key': 1, 'description': 'Select the VGA type.', 'enum': ['cirrus', 'qxl', 'qxl2', 'qxl3', 'qxl4', 'none', 'serial0', 'serial1', 'serial2', 'serial3', 'std', 'virtio', 'vmware'], 'optional': 1, 'type': 'string'}}`, optional): Configure the VGA hardware.
- **virtio[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iothread': {'description': 'Whether to use iothreads for this drive', 'optional': 1, 'type': 'boolean'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}}`, optional): Use volume as VIRTIO hard disk (n is 0 to 15).
- **vmgenid** (`string`, optional): Set VM Generation ID. Use '1' to autogenerate on create or update, pass '0' to disable explicitly.
  - Default: `1 (autogenerated)`; Pattern: `(?:[a-fA-F0-9]{8}(?:-[a-fA-F0-9]{4}){3}-[a-fA-F0-9]{12}|[01])`
- **vmstatestorage** (`string`, format: `pve-storage-id`, optional): Default storage for VM state volumes/files.
- **watchdog** (`string`, format: `pve-qm-watchdog`, optional): Create a virtual hardware watchdog device.

---

### POST `/nodes/{node}/qemu/{vmid}/config`

**Set virtual machine options (asynchrounous API).**

**Parameters:**

- **acpi** (`boolean`, optional): Enable/disable ACPI.
  - Default: `1`
- **agent** (`string`, format: `{'enabled': {'default': 0, 'default_key': 1, 'description': 'Enable/disable Qemu GuestAgent.', 'type': 'boolean'}, 'fstrim_cloned_disks': {'default': 0, 'description': 'Run fstrim after cloning/moving a disk.', 'optional': 1, 'type': 'boolean'}, 'type': {'default': 'virtio', 'description': 'Select the agent type', 'enum': ['virtio', 'isa'], 'optional': 1, 'type': 'string'}}`, optional): Enable/disable Qemu GuestAgent and its properties.
- **arch** (`string`, optional): Virtual processor architecture. Defaults to the host.
  - Values: `x86_64`, `aarch64`
- **args** (`string`, optional): Arbitrary arguments passed to kvm.
- **audio0** (`string`, format: `{'device': {'description': 'Configure an audio device.', 'enum': ['ich9-intel-hda', 'intel-hda', 'AC97'], 'type': 'string'}, 'driver': {'default': 'spice', 'description': 'Driver backend for the audio device.', 'enum': ['spice'], 'optional': 1, 'type': 'string'}}`, optional): Configure a audio device, useful in combination with QXL/Spice.
- **autostart** (`boolean`, optional): Automatic restart after crash (currently ignored).
  - Default: `0`
- **background_delay** (`integer`, optional): Time to wait for the task to finish. We return 'null' if the task finish within that time.
  - Range: min=1 max=30
- **balloon** (`integer`, optional): Amount of target RAM for the VM in MB. Using zero disables the ballon driver.
  - Range: min=0
- **bios** (`string`, optional): Select BIOS implementation.
  - Default: `seabios`; Values: `seabios`, `ovmf`
- **boot** (`string`, format: `pve-qm-boot`, optional): Specify guest boot order. Use with 'order=', usage with no key or 'legacy=' is deprecated.
- **bootdisk** (`string`, format: `pve-qm-bootdisk`, optional): Enable booting from specified disk. Deprecated: Use 'boot: order=foo;bar' instead.
  - Pattern: `(ide|sata|scsi|virtio)\d+`
- **cdrom** (`string`, format: `pve-qm-ide`, optional): This is an alias for option -ide2
- **cicustom** (`string`, format: `pve-qm-cicustom`, optional): cloud-init: Specify custom files to replace the automatically generated ones at start.
- **cipassword** (`string`, optional): cloud-init: Password to assign the user. Using this is generally not recommended. Use ssh keys instead. Also note that older cloud-init versions do not support hashed passwords.
- **citype** (`string`, optional): Specifies the cloud-init configuration format. The default depends on the configured operating system type (`ostype`. We use the `nocloud` format for Linux, and `configdrive2` for windows.
  - Values: `configdrive2`, `nocloud`
- **ciuser** (`string`, optional): cloud-init: User name to change ssh keys and password for instead of the image's configured default user.
- **cores** (`integer`, optional): The number of cores per socket.
  - Default: `1`; Range: min=1
- **cpu** (`string`, format: `pve-vm-cpu-conf`, optional): Emulated CPU type.
- **cpulimit** (`number`, optional): Limit of CPU usage.
  - Default: `0`; Range: min=0 max=128
- **cpuunits** (`integer`, optional): CPU weight for a VM.
  - Default: `1024`; Range: min=2 max=262144
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **description** (`string`, optional): Description for the VM. Only used on the configuration web interface. This is saved as comment inside the configuration file.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **efidisk0** (`string`, format: `{'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}}`, optional): Configure a Disk for storing EFI vars
- **force** (`boolean`, optional): Force physical removal. Without this, we simple remove the disk from the config file and create an additional configuration entry called 'unused[n]', which contains the volume ID. Unlink of unused[n] always cause physical removal.
- **freeze** (`boolean`, optional): Freeze CPU at startup (use 'c' monitor command to start execution).
- **hookscript** (`string`, format: `pve-volume-id`, optional): Script that will be executed during various steps in the vms lifetime.
- **hostpci[n]** (`string`, format: `pve-qm-hostpci`, optional): Map host PCI devices into guest.
- **hotplug** (`string`, format: `pve-hotplug-features`, optional): Selectively enable hotplug features. This is a comma separated list of hotplug features: 'network', 'disk', 'cpu', 'memory' and 'usb'. Use '0' to disable hotplug completely. Value '1' is an alias for the default 'network,disk,usb'.
  - Default: `network,disk,usb`
- **hugepages** (`string`, optional): Enable/disable hugepages memory.
  - Values: `any`, `2`, `1024`
- **ide[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'model': {'description': "The drive's reported model name, url-encoded, up to 40 bytes long.", 'format': 'urlencoded', 'format_description': 'model', 'maxLength': 120, 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as IDE hard disk or CD-ROM (n is 0 to 3).
- **ipconfig[n]** (`string`, format: `pve-qm-ipconfig`, optional): cloud-init: Specify IP addresses and gateways for the corresponding interface.

IP addresses use CIDR notation, gateways are optional but need an IP of the same type specified.

The special string 'dhcp' can be used for IP addresses to use DHCP, in which case no explicit
gateway should be provided.
For IPv6 the special string 'auto' can be used to use stateless autoconfiguration.

If cloud-init is enabled and neither an IPv4 nor an IPv6 address is specified, it defaults to using
dhcp on IPv4.

- **ivshmem** (`string`, format: `{'name': {'description': "The name of the file. Will be prefixed with 'pve-shm-'. Default is the VMID. Will be deleted when the VM is stopped.", 'format_description': 'string', 'optional': 1, 'pattern': '[a-zA-Z0-9\\-]+', 'type': 'string'}, 'size': {'description': 'The size of the file in MB.', 'minimum': 1, 'type': 'integer'}}`, optional): Inter-VM shared memory. Useful for direct communication between VMs, or to the host.
- **keephugepages** (`boolean`, optional): Use together with hugepages. If enabled, hugepages will not not be deleted after VM shutdown and can be used for subsequent starts.
  - Default: `0`
- **keyboard** (`string`, optional): Keybord layout for vnc server. Default is read from the '/etc/pve/datacenter.cfg' configuration file.It should not be necessary to set it.
  - Values: `de`, `de-ch`, `da`, `en-gb`, `en-us`, `es`, `fi`, `fr`, `fr-be`, `fr-ca`, `fr-ch`, `hu`, `is`, `it`, `ja`, `lt`, `mk`, `nl`, `no`, `pl`, `pt`, `pt-br`, `sv`, `sl`, `tr`
- **kvm** (`boolean`, optional): Enable/disable KVM hardware virtualization.
  - Default: `1`
- **localtime** (`boolean`, optional): Set the real time clock to local time. This is enabled by default if ostype indicates a Microsoft OS.
- **lock** (`string`, optional): Lock/unlock the VM.
  - Values: `backup`, `clone`, `create`, `migrate`, `rollback`, `snapshot`, `snapshot-delete`, `suspending`, `suspended`
- **machine** (`string`, optional): Specifies the Qemu machine type.
  - Pattern: `(pc|pc(-i440fx)?-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|q35|pc-q35-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|virt(?:-\d+(\.\d+)+)?(\+pve\d+)?)`
- **memory** (`integer`, optional): Amount of RAM for the VM in MB. This is the maximum available memory when you use the balloon device.
  - Default: `512`; Range: min=16
- **migrate_downtime** (`number`, optional): Set maximum tolerated downtime (in seconds) for migrations.
  - Default: `0.1`; Range: min=0
- **migrate_speed** (`integer`, optional): Set maximum speed (in MB/s) for migrations. Value 0 is no limit.
  - Default: `0`; Range: min=0
- **name** (`string`, format: `dns-name`, optional): Set a name for the VM. Only used on the configuration web interface.
- **nameserver** (`string`, format: `address-list`, optional): cloud-init: Sets DNS server IP address for a container. Create will'
	    .' automatically use the setting from the host if neither searchdomain nor nameserver'
	    .' are set.
- **net[n]** (`string`, format: `{'bridge': {'description': "Bridge to attach the network device to. The Proxmox VE standard bridge\nis called 'vmbr0'.\n\nIf you do not specify a bridge, we create a kvm user (NATed) network\ndevice, which provides DHCP and DNS services. The following addresses\nare used:\n\n 10.0.2.2   Gateway\n 10.0.2.3   DNS Server\n 10.0.2.4   SMB Server\n\nThe DHCP server assign addresses to the guest starting from 10.0.2.15.\n", 'format_description': 'bridge', 'optional': 1, 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'e1000': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82540em': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82544gc': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82545em': {'alias': 'macaddr', 'keyAlias': 'model'}, 'firewall': {'description': 'Whether this interface should be protected by the firewall.', 'optional': 1, 'type': 'boolean'}, 'i82551': {'alias': 'macaddr', 'keyAlias': 'model'}, 'i82557b': {'alias': 'macaddr', 'keyAlias': 'model'}, 'i82559er': {'alias': 'macaddr', 'keyAlias': 'model'}, 'link_down': {'description': 'Whether this interface should be disconnected (like pulling the plug).', 'optional': 1, 'type': 'boolean'}, 'macaddr': {'description': 'MAC address. That address must be unique withing your network. This is automatically generated if not specified.', 'format': 'mac-addr', 'format_description': 'XX:XX:XX:XX:XX:XX', 'optional': 1, 'type': 'string', 'verbose_description': 'A common MAC address with the I/G (Individual/Group) bit not set.'}, 'model': {'default_key': 1, 'description': "Network Card Model. The 'virtio' model provides the best performance with very low CPU overhead. If your guest does not support this driver, it is usually best to use 'e1000'.", 'enum': ['rtl8139', 'ne2k_pci', 'e1000', 'pcnet', 'virtio', 'ne2k_isa', 'i82551', 'i82557b', 'i82559er', 'vmxnet3', 'e1000-82540em', 'e1000-82544gc', 'e1000-82545em'], 'type': 'string'}, 'mtu': {'description': "Force MTU, for VirtIO only. Set to '1' to use the bridge MTU", 'maximum': 65520, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'ne2k_isa': {'alias': 'macaddr', 'keyAlias': 'model'}, 'ne2k_pci': {'alias': 'macaddr', 'keyAlias': 'model'}, 'pcnet': {'alias': 'macaddr', 'keyAlias': 'model'}, 'queues': {'description': 'Number of packet queues to be used on the device.', 'maximum': 16, 'minimum': 0, 'optional': 1, 'type': 'integer'}, 'rate': {'description': 'Rate limit in mbps (megabytes per second) as floating point number.', 'minimum': 0, 'optional': 1, 'type': 'number'}, 'rtl8139': {'alias': 'macaddr', 'keyAlias': 'model'}, 'tag': {'description': 'VLAN tag to apply to packets on this interface.', 'maximum': 4094, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'trunks': {'description': 'VLAN trunks to pass through this interface.', 'format_description': 'vlanid[;vlanid...]', 'optional': 1, 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'virtio': {'alias': 'macaddr', 'keyAlias': 'model'}, 'vmxnet3': {'alias': 'macaddr', 'keyAlias': 'model'}}`, optional): Specify network devices.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **numa** (`boolean`, optional): Enable/disable NUMA.
  - Default: `0`
- **numa[n]** (`string`, format: `{'cpus': {'description': 'CPUs accessing this NUMA node.', 'format_description': 'id[-id];...', 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'hostnodes': {'description': 'Host NUMA nodes to use.', 'format_description': 'id[-id];...', 'optional': 1, 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'memory': {'description': 'Amount of memory this NUMA node provides.', 'optional': 1, 'type': 'number'}, 'policy': {'description': 'NUMA allocation policy.', 'enum': ['preferred', 'bind', 'interleave'], 'optional': 1, 'type': 'string'}}`, optional): NUMA topology.
- **onboot** (`boolean`, optional): Specifies whether a VM will be started during system bootup.
  - Default: `0`
- **ostype** (`string`, optional): Specify guest operating system.
  - Values: `other`, `wxp`, `w2k`, `w2k3`, `w2k8`, `wvista`, `win7`, `win8`, `win10`, `l24`, `l26`, `solaris`
- **parallel[n]** (`string`, optional): Map host parallel devices (n is 0 to 2).
  - Pattern: `/dev/parport\d+|/dev/usb/lp\d+`
- **protection** (`boolean`, optional): Sets the protection flag of the VM. This will disable the remove VM and remove disk operations.
  - Default: `0`
- **reboot** (`boolean`, optional): Allow reboot. If set to '0' the VM exit on reboot.
  - Default: `1`
- **revert** (`string`, format: `pve-configid-list`, optional): Revert a pending change.
- **rng0** (`string`, format: `{'max_bytes': {'default': 1024, 'description': "Maximum bytes of entropy injected into the guest every 'period' milliseconds. Prefer a lower value when using /dev/random as source. Use 0 to disable limiting (potentially dangerous!).", 'optional': 1, 'type': 'integer'}, 'period': {'default': 1000, 'description': "Every 'period' milliseconds the entropy-injection quota is reset, allowing the guest to retrieve another 'max_bytes' of entropy.", 'optional': 1, 'type': 'integer'}, 'source': {'default_key': 1, 'description': "The file on the host to gather entropy from. In most cases /dev/urandom should be preferred over /dev/random to avoid entropy-starvation issues on the host. Using urandom does *not* decrease security in any meaningful way, as it's still seeded from real entropy, and the bytes provided will most likely be mixed with real entropy on the guest as well. /dev/hwrng can be used to pass through a hardware RNG from the host.", 'enum': ['/dev/urandom', '/dev/random', '/dev/hwrng'], 'type': 'string'}}`, optional): Configure a VirtIO-based Random Number Generator.
- **sata[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as SATA hard disk or CD-ROM (n is 0 to 5).
- **scsi[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iothread': {'description': 'Whether to use iothreads for this drive', 'optional': 1, 'type': 'boolean'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'queues': {'description': 'Number of queues.', 'minimum': 2, 'optional': 1, 'type': 'integer'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'scsiblock': {'default': 0, 'description': 'whether to use scsi-block for full passthrough of host block device\n\nWARNING: can lead to I/O errors in combination with low memory or high memory fragmentation on host', 'optional': 1, 'type': 'boolean'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as SCSI hard disk or CD-ROM (n is 0 to 30).
- **scsihw** (`string`, optional): SCSI controller model
  - Default: `lsi`; Values: `lsi`, `lsi53c810`, `virtio-scsi-pci`, `virtio-scsi-single`, `megasas`, `pvscsi`
- **searchdomain** (`string`, optional): cloud-init: Sets DNS search domains for a container. Create will'
	    .' automatically use the setting from the host if neither searchdomain nor nameserver'
	    .' are set.
- **serial[n]** (`string`, optional): Create a serial device inside the VM (n is 0 to 3)
  - Pattern: `(/dev/.+|socket)`
- **shares** (`integer`, optional): Amount of memory shares for auto-ballooning. The larger the number is, the more memory this VM gets. Number is relative to weights of all other running VMs. Using zero disables auto-ballooning. Auto-ballooning is done by pvestatd.
  - Default: `1000`; Range: min=0 max=50000
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **smbios1** (`string`, format: `pve-qm-smbios1`, optional): Specify SMBIOS type 1 fields.
- **smp** (`integer`, optional): The number of CPUs. Please use option -sockets instead.
  - Default: `1`; Range: min=1
- **sockets** (`integer`, optional): The number of CPU sockets.
  - Default: `1`; Range: min=1
- **spice_enhancements** (`string`, format: `{'foldersharing': {'default': '0', 'description': 'Enable folder sharing via SPICE. Needs Spice-WebDAV daemon installed in the VM.', 'optional': 1, 'type': 'boolean'}, 'videostreaming': {'default': 'off', 'description': 'Enable video streaming. Uses compression for detected video streams.', 'enum': ['off', 'all', 'filter'], 'optional': 1, 'type': 'string'}}`, optional): Configure additional enhancements for SPICE.
- **sshkeys** (`string`, format: `urlencoded`, optional): cloud-init: Setup public SSH keys (one key per line, OpenSSH format).
- **startdate** (`string`, optional): Set the initial date of the real time clock. Valid format for date are:'now' or '2006-06-17T16:01:21' or '2006-06-17'.
  - Default: `now`; Pattern: `(now|\d{4}-\d{1,2}-\d{1,2}(T\d{1,2}:\d{1,2}:\d{1,2})?)`
- **startup** (`string`, format: `pve-startup-order`, optional): Startup and shutdown behavior. Order is a non-negative number defining the general startup order. Shutdown in done with reverse ordering. Additionally you can set the 'up' or 'down' delay in seconds, which specifies a delay to wait before the next VM is started or stopped.
- **tablet** (`boolean`, optional): Enable/disable the USB tablet device.
  - Default: `1`
- **tags** (`string`, format: `pve-tag-list`, optional): Tags of the VM. This is only meta information.
- **tdf** (`boolean`, optional): Enable/disable time drift fix.
  - Default: `0`
- **template** (`boolean`, optional): Enable/disable Template.
  - Default: `0`
- **unused[n]** (`string`, format: `{'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id', 'format_description': 'volume', 'type': 'string'}, 'volume': {'alias': 'file'}}`, optional): Reference to unused volumes. This is used internally, and should not be modified manually.
- **usb[n]** (`string`, format: `{'host': {'default_key': 1, 'description': "The Host USB device or port or the value 'spice'. HOSTUSBDEVICE syntax is:\n\n 'bus-port(.port)*' (decimal numbers) or\n 'vendor_id:product_id' (hexadeciaml numbers) or\n 'spice'\n\nYou can use the 'lsusb -t' command to list existing usb devices.\n\nNOTE: This option allows direct access to host hardware. So it is no longer possible to migrate such\nmachines - use with special care.\n\nThe value 'spice' can be used to add a usb redirection devices for spice.\n", 'format': 'pve-qm-usb-device', 'format_description': 'HOSTUSBDEVICE|spice', 'type': 'string'}, 'usb3': {'default': 0, 'description': 'Specifies whether if given host option is a USB3 device or port.', 'optional': 1, 'type': 'boolean'}}`, optional): Configure an USB device (n is 0 to 4).
- **vcpus** (`integer`, optional): Number of hotplugged vcpus.
  - Default: `0`; Range: min=1
- **vga** (`string`, format: `{'memory': {'description': 'Sets the VGA memory (in MiB). Has no effect with serial display.', 'maximum': 512, 'minimum': 4, 'optional': 1, 'type': 'integer'}, 'type': {'default': 'std', 'default_key': 1, 'description': 'Select the VGA type.', 'enum': ['cirrus', 'qxl', 'qxl2', 'qxl3', 'qxl4', 'none', 'serial0', 'serial1', 'serial2', 'serial3', 'std', 'virtio', 'vmware'], 'optional': 1, 'type': 'string'}}`, optional): Configure the VGA hardware.
- **virtio[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iothread': {'description': 'Whether to use iothreads for this drive', 'optional': 1, 'type': 'boolean'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}}`, optional): Use volume as VIRTIO hard disk (n is 0 to 15).
- **vmgenid** (`string`, optional): Set VM Generation ID. Use '1' to autogenerate on create or update, pass '0' to disable explicitly.
  - Default: `1 (autogenerated)`; Pattern: `(?:[a-fA-F0-9]{8}(?:-[a-fA-F0-9]{4}){3}-[a-fA-F0-9]{12}|[01])`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1
- **vmstatestorage** (`string`, format: `pve-storage-id`, optional): Default storage for VM state volumes/files.
- **watchdog** (`string`, format: `pve-qm-watchdog`, optional): Create a virtual hardware watchdog device.

**Returns:** `string`

---

### PUT `/nodes/{node}/qemu/{vmid}/config`

**Set virtual machine options (synchrounous API) - You should consider using the POST method instead for any actions involving hotplug or storage allocation.**

**Parameters:**

- **acpi** (`boolean`, optional): Enable/disable ACPI.
  - Default: `1`
- **agent** (`string`, format: `{'enabled': {'default': 0, 'default_key': 1, 'description': 'Enable/disable Qemu GuestAgent.', 'type': 'boolean'}, 'fstrim_cloned_disks': {'default': 0, 'description': 'Run fstrim after cloning/moving a disk.', 'optional': 1, 'type': 'boolean'}, 'type': {'default': 'virtio', 'description': 'Select the agent type', 'enum': ['virtio', 'isa'], 'optional': 1, 'type': 'string'}}`, optional): Enable/disable Qemu GuestAgent and its properties.
- **arch** (`string`, optional): Virtual processor architecture. Defaults to the host.
  - Values: `x86_64`, `aarch64`
- **args** (`string`, optional): Arbitrary arguments passed to kvm.
- **audio0** (`string`, format: `{'device': {'description': 'Configure an audio device.', 'enum': ['ich9-intel-hda', 'intel-hda', 'AC97'], 'type': 'string'}, 'driver': {'default': 'spice', 'description': 'Driver backend for the audio device.', 'enum': ['spice'], 'optional': 1, 'type': 'string'}}`, optional): Configure a audio device, useful in combination with QXL/Spice.
- **autostart** (`boolean`, optional): Automatic restart after crash (currently ignored).
  - Default: `0`
- **balloon** (`integer`, optional): Amount of target RAM for the VM in MB. Using zero disables the ballon driver.
  - Range: min=0
- **bios** (`string`, optional): Select BIOS implementation.
  - Default: `seabios`; Values: `seabios`, `ovmf`
- **boot** (`string`, format: `pve-qm-boot`, optional): Specify guest boot order. Use with 'order=', usage with no key or 'legacy=' is deprecated.
- **bootdisk** (`string`, format: `pve-qm-bootdisk`, optional): Enable booting from specified disk. Deprecated: Use 'boot: order=foo;bar' instead.
  - Pattern: `(ide|sata|scsi|virtio)\d+`
- **cdrom** (`string`, format: `pve-qm-ide`, optional): This is an alias for option -ide2
- **cicustom** (`string`, format: `pve-qm-cicustom`, optional): cloud-init: Specify custom files to replace the automatically generated ones at start.
- **cipassword** (`string`, optional): cloud-init: Password to assign the user. Using this is generally not recommended. Use ssh keys instead. Also note that older cloud-init versions do not support hashed passwords.
- **citype** (`string`, optional): Specifies the cloud-init configuration format. The default depends on the configured operating system type (`ostype`. We use the `nocloud` format for Linux, and `configdrive2` for windows.
  - Values: `configdrive2`, `nocloud`
- **ciuser** (`string`, optional): cloud-init: User name to change ssh keys and password for instead of the image's configured default user.
- **cores** (`integer`, optional): The number of cores per socket.
  - Default: `1`; Range: min=1
- **cpu** (`string`, format: `pve-vm-cpu-conf`, optional): Emulated CPU type.
- **cpulimit** (`number`, optional): Limit of CPU usage.
  - Default: `0`; Range: min=0 max=128
- **cpuunits** (`integer`, optional): CPU weight for a VM.
  - Default: `1024`; Range: min=2 max=262144
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **description** (`string`, optional): Description for the VM. Only used on the configuration web interface. This is saved as comment inside the configuration file.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **efidisk0** (`string`, format: `{'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}}`, optional): Configure a Disk for storing EFI vars
- **force** (`boolean`, optional): Force physical removal. Without this, we simple remove the disk from the config file and create an additional configuration entry called 'unused[n]', which contains the volume ID. Unlink of unused[n] always cause physical removal.
- **freeze** (`boolean`, optional): Freeze CPU at startup (use 'c' monitor command to start execution).
- **hookscript** (`string`, format: `pve-volume-id`, optional): Script that will be executed during various steps in the vms lifetime.
- **hostpci[n]** (`string`, format: `pve-qm-hostpci`, optional): Map host PCI devices into guest.
- **hotplug** (`string`, format: `pve-hotplug-features`, optional): Selectively enable hotplug features. This is a comma separated list of hotplug features: 'network', 'disk', 'cpu', 'memory' and 'usb'. Use '0' to disable hotplug completely. Value '1' is an alias for the default 'network,disk,usb'.
  - Default: `network,disk,usb`
- **hugepages** (`string`, optional): Enable/disable hugepages memory.
  - Values: `any`, `2`, `1024`
- **ide[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'model': {'description': "The drive's reported model name, url-encoded, up to 40 bytes long.", 'format': 'urlencoded', 'format_description': 'model', 'maxLength': 120, 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as IDE hard disk or CD-ROM (n is 0 to 3).
- **ipconfig[n]** (`string`, format: `pve-qm-ipconfig`, optional): cloud-init: Specify IP addresses and gateways for the corresponding interface.

IP addresses use CIDR notation, gateways are optional but need an IP of the same type specified.

The special string 'dhcp' can be used for IP addresses to use DHCP, in which case no explicit
gateway should be provided.
For IPv6 the special string 'auto' can be used to use stateless autoconfiguration.

If cloud-init is enabled and neither an IPv4 nor an IPv6 address is specified, it defaults to using
dhcp on IPv4.

- **ivshmem** (`string`, format: `{'name': {'description': "The name of the file. Will be prefixed with 'pve-shm-'. Default is the VMID. Will be deleted when the VM is stopped.", 'format_description': 'string', 'optional': 1, 'pattern': '[a-zA-Z0-9\\-]+', 'type': 'string'}, 'size': {'description': 'The size of the file in MB.', 'minimum': 1, 'type': 'integer'}}`, optional): Inter-VM shared memory. Useful for direct communication between VMs, or to the host.
- **keephugepages** (`boolean`, optional): Use together with hugepages. If enabled, hugepages will not not be deleted after VM shutdown and can be used for subsequent starts.
  - Default: `0`
- **keyboard** (`string`, optional): Keybord layout for vnc server. Default is read from the '/etc/pve/datacenter.cfg' configuration file.It should not be necessary to set it.
  - Values: `de`, `de-ch`, `da`, `en-gb`, `en-us`, `es`, `fi`, `fr`, `fr-be`, `fr-ca`, `fr-ch`, `hu`, `is`, `it`, `ja`, `lt`, `mk`, `nl`, `no`, `pl`, `pt`, `pt-br`, `sv`, `sl`, `tr`
- **kvm** (`boolean`, optional): Enable/disable KVM hardware virtualization.
  - Default: `1`
- **localtime** (`boolean`, optional): Set the real time clock to local time. This is enabled by default if ostype indicates a Microsoft OS.
- **lock** (`string`, optional): Lock/unlock the VM.
  - Values: `backup`, `clone`, `create`, `migrate`, `rollback`, `snapshot`, `snapshot-delete`, `suspending`, `suspended`
- **machine** (`string`, optional): Specifies the Qemu machine type.
  - Pattern: `(pc|pc(-i440fx)?-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|q35|pc-q35-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|virt(?:-\d+(\.\d+)+)?(\+pve\d+)?)`
- **memory** (`integer`, optional): Amount of RAM for the VM in MB. This is the maximum available memory when you use the balloon device.
  - Default: `512`; Range: min=16
- **migrate_downtime** (`number`, optional): Set maximum tolerated downtime (in seconds) for migrations.
  - Default: `0.1`; Range: min=0
- **migrate_speed** (`integer`, optional): Set maximum speed (in MB/s) for migrations. Value 0 is no limit.
  - Default: `0`; Range: min=0
- **name** (`string`, format: `dns-name`, optional): Set a name for the VM. Only used on the configuration web interface.
- **nameserver** (`string`, format: `address-list`, optional): cloud-init: Sets DNS server IP address for a container. Create will'
	    .' automatically use the setting from the host if neither searchdomain nor nameserver'
	    .' are set.
- **net[n]** (`string`, format: `{'bridge': {'description': "Bridge to attach the network device to. The Proxmox VE standard bridge\nis called 'vmbr0'.\n\nIf you do not specify a bridge, we create a kvm user (NATed) network\ndevice, which provides DHCP and DNS services. The following addresses\nare used:\n\n 10.0.2.2   Gateway\n 10.0.2.3   DNS Server\n 10.0.2.4   SMB Server\n\nThe DHCP server assign addresses to the guest starting from 10.0.2.15.\n", 'format_description': 'bridge', 'optional': 1, 'pattern': '[-_.\\w\\d]+', 'type': 'string'}, 'e1000': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82540em': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82544gc': {'alias': 'macaddr', 'keyAlias': 'model'}, 'e1000-82545em': {'alias': 'macaddr', 'keyAlias': 'model'}, 'firewall': {'description': 'Whether this interface should be protected by the firewall.', 'optional': 1, 'type': 'boolean'}, 'i82551': {'alias': 'macaddr', 'keyAlias': 'model'}, 'i82557b': {'alias': 'macaddr', 'keyAlias': 'model'}, 'i82559er': {'alias': 'macaddr', 'keyAlias': 'model'}, 'link_down': {'description': 'Whether this interface should be disconnected (like pulling the plug).', 'optional': 1, 'type': 'boolean'}, 'macaddr': {'description': 'MAC address. That address must be unique withing your network. This is automatically generated if not specified.', 'format': 'mac-addr', 'format_description': 'XX:XX:XX:XX:XX:XX', 'optional': 1, 'type': 'string', 'verbose_description': 'A common MAC address with the I/G (Individual/Group) bit not set.'}, 'model': {'default_key': 1, 'description': "Network Card Model. The 'virtio' model provides the best performance with very low CPU overhead. If your guest does not support this driver, it is usually best to use 'e1000'.", 'enum': ['rtl8139', 'ne2k_pci', 'e1000', 'pcnet', 'virtio', 'ne2k_isa', 'i82551', 'i82557b', 'i82559er', 'vmxnet3', 'e1000-82540em', 'e1000-82544gc', 'e1000-82545em'], 'type': 'string'}, 'mtu': {'description': "Force MTU, for VirtIO only. Set to '1' to use the bridge MTU", 'maximum': 65520, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'ne2k_isa': {'alias': 'macaddr', 'keyAlias': 'model'}, 'ne2k_pci': {'alias': 'macaddr', 'keyAlias': 'model'}, 'pcnet': {'alias': 'macaddr', 'keyAlias': 'model'}, 'queues': {'description': 'Number of packet queues to be used on the device.', 'maximum': 16, 'minimum': 0, 'optional': 1, 'type': 'integer'}, 'rate': {'description': 'Rate limit in mbps (megabytes per second) as floating point number.', 'minimum': 0, 'optional': 1, 'type': 'number'}, 'rtl8139': {'alias': 'macaddr', 'keyAlias': 'model'}, 'tag': {'description': 'VLAN tag to apply to packets on this interface.', 'maximum': 4094, 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'trunks': {'description': 'VLAN trunks to pass through this interface.', 'format_description': 'vlanid[;vlanid...]', 'optional': 1, 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'virtio': {'alias': 'macaddr', 'keyAlias': 'model'}, 'vmxnet3': {'alias': 'macaddr', 'keyAlias': 'model'}}`, optional): Specify network devices.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **numa** (`boolean`, optional): Enable/disable NUMA.
  - Default: `0`
- **numa[n]** (`string`, format: `{'cpus': {'description': 'CPUs accessing this NUMA node.', 'format_description': 'id[-id];...', 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'hostnodes': {'description': 'Host NUMA nodes to use.', 'format_description': 'id[-id];...', 'optional': 1, 'pattern': '(?^:\\d+(?:-\\d+)?(?:;\\d+(?:-\\d+)?)*)', 'type': 'string'}, 'memory': {'description': 'Amount of memory this NUMA node provides.', 'optional': 1, 'type': 'number'}, 'policy': {'description': 'NUMA allocation policy.', 'enum': ['preferred', 'bind', 'interleave'], 'optional': 1, 'type': 'string'}}`, optional): NUMA topology.
- **onboot** (`boolean`, optional): Specifies whether a VM will be started during system bootup.
  - Default: `0`
- **ostype** (`string`, optional): Specify guest operating system.
  - Values: `other`, `wxp`, `w2k`, `w2k3`, `w2k8`, `wvista`, `win7`, `win8`, `win10`, `l24`, `l26`, `solaris`
- **parallel[n]** (`string`, optional): Map host parallel devices (n is 0 to 2).
  - Pattern: `/dev/parport\d+|/dev/usb/lp\d+`
- **protection** (`boolean`, optional): Sets the protection flag of the VM. This will disable the remove VM and remove disk operations.
  - Default: `0`
- **reboot** (`boolean`, optional): Allow reboot. If set to '0' the VM exit on reboot.
  - Default: `1`
- **revert** (`string`, format: `pve-configid-list`, optional): Revert a pending change.
- **rng0** (`string`, format: `{'max_bytes': {'default': 1024, 'description': "Maximum bytes of entropy injected into the guest every 'period' milliseconds. Prefer a lower value when using /dev/random as source. Use 0 to disable limiting (potentially dangerous!).", 'optional': 1, 'type': 'integer'}, 'period': {'default': 1000, 'description': "Every 'period' milliseconds the entropy-injection quota is reset, allowing the guest to retrieve another 'max_bytes' of entropy.", 'optional': 1, 'type': 'integer'}, 'source': {'default_key': 1, 'description': "The file on the host to gather entropy from. In most cases /dev/urandom should be preferred over /dev/random to avoid entropy-starvation issues on the host. Using urandom does *not* decrease security in any meaningful way, as it's still seeded from real entropy, and the bytes provided will most likely be mixed with real entropy on the guest as well. /dev/hwrng can be used to pass through a hardware RNG from the host.", 'enum': ['/dev/urandom', '/dev/random', '/dev/hwrng'], 'type': 'string'}}`, optional): Configure a VirtIO-based Random Number Generator.
- **sata[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as SATA hard disk or CD-ROM (n is 0 to 5).
- **scsi[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iothread': {'description': 'Whether to use iothreads for this drive', 'optional': 1, 'type': 'boolean'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'queues': {'description': 'Number of queues.', 'minimum': 2, 'optional': 1, 'type': 'integer'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'scsiblock': {'default': 0, 'description': 'whether to use scsi-block for full passthrough of host block device\n\nWARNING: can lead to I/O errors in combination with low memory or high memory fragmentation on host', 'optional': 1, 'type': 'boolean'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'ssd': {'description': 'Whether to expose this drive as an SSD, rather than a rotational hard disk.', 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'wwn': {'description': "The drive's worldwide name, encoded as 16 bytes hex string, prefixed by '0x'.", 'format_description': 'wwn', 'optional': 1, 'pattern': '(?^:^(0x)[0-9a-fA-F]{16})', 'type': 'string'}}`, optional): Use volume as SCSI hard disk or CD-ROM (n is 0 to 30).
- **scsihw** (`string`, optional): SCSI controller model
  - Default: `lsi`; Values: `lsi`, `lsi53c810`, `virtio-scsi-pci`, `virtio-scsi-single`, `megasas`, `pvscsi`
- **searchdomain** (`string`, optional): cloud-init: Sets DNS search domains for a container. Create will'
	    .' automatically use the setting from the host if neither searchdomain nor nameserver'
	    .' are set.
- **serial[n]** (`string`, optional): Create a serial device inside the VM (n is 0 to 3)
  - Pattern: `(/dev/.+|socket)`
- **shares** (`integer`, optional): Amount of memory shares for auto-ballooning. The larger the number is, the more memory this VM gets. Number is relative to weights of all other running VMs. Using zero disables auto-ballooning. Auto-ballooning is done by pvestatd.
  - Default: `1000`; Range: min=0 max=50000
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **smbios1** (`string`, format: `pve-qm-smbios1`, optional): Specify SMBIOS type 1 fields.
- **smp** (`integer`, optional): The number of CPUs. Please use option -sockets instead.
  - Default: `1`; Range: min=1
- **sockets** (`integer`, optional): The number of CPU sockets.
  - Default: `1`; Range: min=1
- **spice_enhancements** (`string`, format: `{'foldersharing': {'default': '0', 'description': 'Enable folder sharing via SPICE. Needs Spice-WebDAV daemon installed in the VM.', 'optional': 1, 'type': 'boolean'}, 'videostreaming': {'default': 'off', 'description': 'Enable video streaming. Uses compression for detected video streams.', 'enum': ['off', 'all', 'filter'], 'optional': 1, 'type': 'string'}}`, optional): Configure additional enhancements for SPICE.
- **sshkeys** (`string`, format: `urlencoded`, optional): cloud-init: Setup public SSH keys (one key per line, OpenSSH format).
- **startdate** (`string`, optional): Set the initial date of the real time clock. Valid format for date are:'now' or '2006-06-17T16:01:21' or '2006-06-17'.
  - Default: `now`; Pattern: `(now|\d{4}-\d{1,2}-\d{1,2}(T\d{1,2}:\d{1,2}:\d{1,2})?)`
- **startup** (`string`, format: `pve-startup-order`, optional): Startup and shutdown behavior. Order is a non-negative number defining the general startup order. Shutdown in done with reverse ordering. Additionally you can set the 'up' or 'down' delay in seconds, which specifies a delay to wait before the next VM is started or stopped.
- **tablet** (`boolean`, optional): Enable/disable the USB tablet device.
  - Default: `1`
- **tags** (`string`, format: `pve-tag-list`, optional): Tags of the VM. This is only meta information.
- **tdf** (`boolean`, optional): Enable/disable time drift fix.
  - Default: `0`
- **template** (`boolean`, optional): Enable/disable Template.
  - Default: `0`
- **unused[n]** (`string`, format: `{'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id', 'format_description': 'volume', 'type': 'string'}, 'volume': {'alias': 'file'}}`, optional): Reference to unused volumes. This is used internally, and should not be modified manually.
- **usb[n]** (`string`, format: `{'host': {'default_key': 1, 'description': "The Host USB device or port or the value 'spice'. HOSTUSBDEVICE syntax is:\n\n 'bus-port(.port)*' (decimal numbers) or\n 'vendor_id:product_id' (hexadeciaml numbers) or\n 'spice'\n\nYou can use the 'lsusb -t' command to list existing usb devices.\n\nNOTE: This option allows direct access to host hardware. So it is no longer possible to migrate such\nmachines - use with special care.\n\nThe value 'spice' can be used to add a usb redirection devices for spice.\n", 'format': 'pve-qm-usb-device', 'format_description': 'HOSTUSBDEVICE|spice', 'type': 'string'}, 'usb3': {'default': 0, 'description': 'Specifies whether if given host option is a USB3 device or port.', 'optional': 1, 'type': 'boolean'}}`, optional): Configure an USB device (n is 0 to 4).
- **vcpus** (`integer`, optional): Number of hotplugged vcpus.
  - Default: `0`; Range: min=1
- **vga** (`string`, format: `{'memory': {'description': 'Sets the VGA memory (in MiB). Has no effect with serial display.', 'maximum': 512, 'minimum': 4, 'optional': 1, 'type': 'integer'}, 'type': {'default': 'std', 'default_key': 1, 'description': 'Select the VGA type.', 'enum': ['cirrus', 'qxl', 'qxl2', 'qxl3', 'qxl4', 'none', 'serial0', 'serial1', 'serial2', 'serial3', 'std', 'virtio', 'vmware'], 'optional': 1, 'type': 'string'}}`, optional): Configure the VGA hardware.
- **virtio[n]** (`string`, format: `{'aio': {'description': 'AIO type to use.', 'enum': ['native', 'threads'], 'optional': 1, 'type': 'string'}, 'backup': {'description': 'Whether the drive should be included when making backups.', 'optional': 1, 'type': 'boolean'}, 'bps': {'description': 'Maximum r/w speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_rd': {'description': 'Maximum read speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_rd_length': {'alias': 'bps_rd_max_length'}, 'bps_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'bps_wr': {'description': 'Maximum write speed in bytes per second.', 'format_description': 'bps', 'optional': 1, 'type': 'integer'}, 'bps_wr_length': {'alias': 'bps_wr_max_length'}, 'bps_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'cache': {'description': "The drive's cache mode", 'enum': ['none', 'writethrough', 'writeback', 'unsafe', 'directsync'], 'optional': 1, 'type': 'string'}, 'cyls': {'description': "Force the drive's physical geometry to have a specific cylinder count.", 'optional': 1, 'type': 'integer'}, 'detect_zeroes': {'description': 'Controls whether to detect and try to optimize writes of zeroes.', 'optional': 1, 'type': 'boolean'}, 'discard': {'description': 'Controls whether to pass discard/trim requests to the underlying storage.', 'enum': ['ignore', 'on'], 'optional': 1, 'type': 'string'}, 'file': {'default_key': 1, 'description': "The drive's backing volume.", 'format': 'pve-volume-id-or-qm-path', 'format_description': 'volume', 'type': 'string'}, 'format': {'description': "The drive's backing file's data format.", 'enum': ['raw', 'cow', 'qcow', 'qed', 'qcow2', 'vmdk', 'cloop'], 'optional': 1, 'type': 'string'}, 'heads': {'description': "Force the drive's physical geometry to have a specific head count.", 'optional': 1, 'type': 'integer'}, 'iops': {'description': 'Maximum r/w I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max': {'description': 'Maximum unthrottled r/w I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_max_length': {'description': 'Maximum length of I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_rd': {'description': 'Maximum read I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_length': {'alias': 'iops_rd_max_length'}, 'iops_rd_max': {'description': 'Maximum unthrottled read I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_rd_max_length': {'description': 'Maximum length of read I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iops_wr': {'description': 'Maximum write I/O in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_length': {'alias': 'iops_wr_max_length'}, 'iops_wr_max': {'description': 'Maximum unthrottled write I/O pool in operations per second.', 'format_description': 'iops', 'optional': 1, 'type': 'integer'}, 'iops_wr_max_length': {'description': 'Maximum length of write I/O bursts in seconds.', 'format_description': 'seconds', 'minimum': 1, 'optional': 1, 'type': 'integer'}, 'iothread': {'description': 'Whether to use iothreads for this drive', 'optional': 1, 'type': 'boolean'}, 'mbps': {'description': 'Maximum r/w speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_max': {'description': 'Maximum unthrottled r/w pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd': {'description': 'Maximum read speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_rd_max': {'description': 'Maximum unthrottled read pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr': {'description': 'Maximum write speed in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'mbps_wr_max': {'description': 'Maximum unthrottled write pool in megabytes per second.', 'format_description': 'mbps', 'optional': 1, 'type': 'number'}, 'media': {'default': 'disk', 'description': "The drive's media type.", 'enum': ['cdrom', 'disk'], 'optional': 1, 'type': 'string'}, 'replicate': {'default': 1, 'description': 'Whether the drive should considered for replication jobs.', 'optional': 1, 'type': 'boolean'}, 'rerror': {'description': 'Read error action.', 'enum': ['ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}, 'secs': {'description': "Force the drive's physical geometry to have a specific sector count.", 'optional': 1, 'type': 'integer'}, 'serial': {'description': "The drive's reported serial number, url-encoded, up to 20 bytes long.", 'format': 'urlencoded', 'format_description': 'serial', 'maxLength': 60, 'optional': 1, 'type': 'string'}, 'shared': {'default': 0, 'description': 'Mark this locally-managed volume as available on all nodes', 'optional': 1, 'type': 'boolean', 'verbose_description': 'Mark this locally-managed volume as available on all nodes.\n\nWARNING: This option does not share the volume automatically, it assumes it is shared already!'}, 'size': {'description': 'Disk size. This is purely informational and has no effect.', 'format': 'disk-size', 'format_description': 'DiskSize', 'optional': 1, 'type': 'string'}, 'snapshot': {'description': "Controls qemu's snapshot mode feature. If activated, changes made to the disk are temporary and will be discarded when the VM is shutdown.", 'optional': 1, 'type': 'boolean'}, 'trans': {'description': 'Force disk geometry bios translation mode.', 'enum': ['none', 'lba', 'auto'], 'optional': 1, 'type': 'string'}, 'volume': {'alias': 'file'}, 'werror': {'description': 'Write error action.', 'enum': ['enospc', 'ignore', 'report', 'stop'], 'optional': 1, 'type': 'string'}}`, optional): Use volume as VIRTIO hard disk (n is 0 to 15).
- **vmgenid** (`string`, optional): Set VM Generation ID. Use '1' to autogenerate on create or update, pass '0' to disable explicitly.
  - Default: `1 (autogenerated)`; Pattern: `(?:[a-fA-F0-9]{8}(?:-[a-fA-F0-9]{4}){3}-[a-fA-F0-9]{12}|[01])`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1
- **vmstatestorage** (`string`, format: `pve-storage-id`, optional): Default storage for VM state volumes/files.
- **watchdog** (`string`, format: `pve-qm-watchdog`, optional): Create a virtual hardware watchdog device.

---

### GET `/nodes/{node}/qemu/{vmid}/pending`

**Get the virtual machine configuration with both current and pending values.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### PUT `/nodes/{node}/qemu/{vmid}/unlink`

**Unlink/delete disk images.**

**Parameters:**

- **force** (`boolean`, optional): Force physical removal. Without this, we simple remove the disk from the config file and create an additional configuration entry called 'unused[n]', which contains the volume ID. Unlink of unused[n] always cause physical removal.
- **idlist** (`string`, format: `pve-configid-list`, required): A list of disk IDs you want to delete.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### POST `/nodes/{node}/qemu/{vmid}/vncproxy`

**Creates a TCP VNC proxy connections.**

**Parameters:**

- **generate-password** (`boolean`, optional): Generates a random password to be used as ticket instead of the API ticket.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1
- **websocket** (`boolean`, optional): starts websockify instead of vncproxy

**Returns:** `object`

- **cert** (`string`, required): No description
- **password** (`string`, optional): Returned if requested with 'generate-password' param. Consists of printable ASCII characters ('!' .. '~').
- **port** (`integer`, required): No description
- **ticket** (`string`, required): No description
- **upid** (`string`, required): No description
- **user** (`string`, required): No description

---

### POST `/nodes/{node}/qemu/{vmid}/termproxy`

**Creates a TCP proxy connections.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **serial** (`string`, optional): opens a serial terminal (defaults to display)
  - Values: `serial0`, `serial1`, `serial2`, `serial3`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **port** (`integer`, required): No description
- **ticket** (`string`, required): No description
- **upid** (`string`, required): No description
- **user** (`string`, required): No description

---

### GET `/nodes/{node}/qemu/{vmid}/vncwebsocket`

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

### POST `/nodes/{node}/qemu/{vmid}/spiceproxy`

**Returns a SPICE configuration to connect to the VM.**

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

### GET `/nodes/{node}/qemu/{vmid}/status`

**Directory index**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### GET `/nodes/{node}/qemu/{vmid}/status/current`

**Get virtual machine status.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **agent** (`boolean`, optional): Qemu GuestAgent enabled in config.
- **cpus** (`number`, optional): Maximum usable CPUs.
- **ha** (`object`, required): HA manager service status.
- **lock** (`string`, optional): The current config lock, if any.
- **maxdisk** (`integer`, optional): Root disk size in bytes.
- **maxmem** (`integer`, optional): Maximum memory in bytes.
- **name** (`string`, optional): VM name.
- **pid** (`integer`, optional): PID of running qemu process.
- **qmpstatus** (`string`, optional): Qemu QMP agent status.
- **spice** (`boolean`, optional): Qemu VGA configuration supports spice.
- **status** (`string`, required): Qemu process status.
  - Values: `stopped`, `running`
- **tags** (`string`, optional): The current configured tags, if any
- **uptime** (`integer`, optional): Uptime.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### POST `/nodes/{node}/qemu/{vmid}/status/start`

**Start virtual machine.**

**Parameters:**

- **force-cpu** (`string`, optional): Override QEMU's -cpu argument with the given string.
- **machine** (`string`, optional): Specifies the Qemu machine type.
  - Pattern: `(pc|pc(-i440fx)?-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|q35|pc-q35-\d+(\.\d+)+(\+pve\d+)?(\.pxe)?|virt(?:-\d+(\.\d+)+)?(\+pve\d+)?)`
- **migratedfrom** (`string`, format: `pve-node`, optional): The cluster node name.
- **migration_network** (`string`, format: `CIDR`, optional): CIDR of the (sub) network that is used for migration.
- **migration_type** (`string`, optional): Migration traffic is encrypted using an SSH tunnel by default. On secure, completely private networks this can be disabled to increase performance.
  - Values: `secure`, `insecure`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **stateuri** (`string`, optional): Some command save/restore state from this location.
- **targetstorage** (`string`, format: `storagepair-list`, optional): Mapping from source to target storages. Providing only a single storage ID maps all source storages to that storage. Providing the special value '1' will map each source storage to itself.
- **timeout** (`integer`, optional): Wait maximal timeout seconds.
  - Default: `max(30, vm memory in GiB)`; Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/qemu/{vmid}/status/stop`

**Stop virtual machine. The qemu process will exit immediately. Thisis akin to pulling the power plug of a running computer and may damage the VM data**

**Parameters:**

- **keepActive** (`boolean`, optional): Do not deactivate storage volumes.
  - Default: `0`
- **migratedfrom** (`string`, format: `pve-node`, optional): The cluster node name.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **timeout** (`integer`, optional): Wait maximal timeout seconds.
  - Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/qemu/{vmid}/status/reset`

**Reset virtual machine.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/qemu/{vmid}/status/shutdown`

**Shutdown virtual machine. This is similar to pressing the power button on a physical machine.This will send an ACPI event for the guest OS, which should then proceed to a clean shutdown.**

**Parameters:**

- **forceStop** (`boolean`, optional): Make sure the VM stops.
  - Default: `0`
- **keepActive** (`boolean`, optional): Do not deactivate storage volumes.
  - Default: `0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **timeout** (`integer`, optional): Wait maximal timeout seconds.
  - Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/qemu/{vmid}/status/reboot`

**Reboot the VM by shutting it down, and starting it again. Applies pending changes.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **timeout** (`integer`, optional): Wait maximal timeout seconds for the shutdown.
  - Range: min=0
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/qemu/{vmid}/status/suspend`

**Suspend virtual machine.**

**Permissions:** You need 'VM.PowerMgmt' on /vms/{vmid}, and if you have set 'todisk', you need also 'VM.Config.Disk' on /vms/{vmid} and 'Datastore.AllocateSpace' on the storage for the vmstate.

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **statestorage** (`string`, format: `pve-storage-id`, optional): The storage for the VM state
- **todisk** (`boolean`, optional): If set, suspends the VM to disk. Will be resumed on next VM start.
  - Default: `0`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/qemu/{vmid}/status/resume`

**Resume virtual machine.**

**Parameters:**

- **nocheck** (`boolean`, optional): No description
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### PUT `/nodes/{node}/qemu/{vmid}/sendkey`

**Send key event to virtual machine.**

**Parameters:**

- **key** (`string`, required): The key (qemu monitor encoding).
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/qemu/{vmid}/feature`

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
- **nodes** (`array`, required): No description

---

### POST `/nodes/{node}/qemu/{vmid}/clone`

**Create a copy of virtual machine/template.**

**Permissions:** You need 'VM.Clone' permissions on /vms/{vmid}, and 'VM.Allocate' permissions on /vms/{newid} (or on the VM pool /pool/{pool}). You also need 'Datastore.AllocateSpace' on any used storage.

**Parameters:**

- **bwlimit** (`integer`, optional): Override I/O bandwidth limit (in KiB/s).
  - Default: `clone limit from datacenter or storage config`; Range: min=0
- **description** (`string`, optional): Description for the new VM.
- **format** (`string`, optional): Target format for file storage. Only valid for full clone.
  - Values: `raw`, `qcow2`, `vmdk`
- **full** (`boolean`, optional): Create a full copy of all disks. This is always done when you clone a normal VM. For VM templates, we try to create a linked clone by default.
- **name** (`string`, format: `dns-name`, optional): Set a name for the new VM.
- **newid** (`integer`, format: `pve-vmid`, required): VMID for the clone.
  - Range: min=1
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pool** (`string`, format: `pve-poolid`, optional): Add the new VM to the specified pool.
- **snapname** (`string`, format: `pve-configid`, optional): The name of the snapshot.
- **storage** (`string`, format: `pve-storage-id`, optional): Target storage for full clone.
- **target** (`string`, format: `pve-node`, optional): Target node. Only allowed if the original VM is on shared storage.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/qemu/{vmid}/move_disk`

**Move volume to different storage.**

**Permissions:** You need 'VM.Config.Disk' permissions on /vms/{vmid}, and 'Datastore.AllocateSpace' permissions on the storage.

**Parameters:**

- **bwlimit** (`integer`, optional): Override I/O bandwidth limit (in KiB/s).
  - Default: `move limit from datacenter or storage config`; Range: min=0
- **delete** (`boolean`, optional): Delete the original disk after successful copy. By default the original disk is kept as unused disk.
  - Default: `0`
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **disk** (`string`, required): The disk you want to move.
  - Values: `ide0`, `ide1`, `ide2`, `ide3`, `scsi0`, `scsi1`, `scsi2`, `scsi3`, `scsi4`, `scsi5`, `scsi6`, `scsi7`, `scsi8`, `scsi9`, `scsi10`, `scsi11`, `scsi12`, `scsi13`, `scsi14`, `scsi15`, `scsi16`, `scsi17`, `scsi18`, `scsi19`, `scsi20`, `scsi21`, `scsi22`, `scsi23`, `scsi24`, `scsi25`, `scsi26`, `scsi27`, `scsi28`, `scsi29`, `scsi30`, `virtio0`, `virtio1`, `virtio2`, `virtio3`, `virtio4`, `virtio5`, `virtio6`, `virtio7`, `virtio8`, `virtio9`, `virtio10`, `virtio11`, `virtio12`, `virtio13`, `virtio14`, `virtio15`, `sata0`, `sata1`, `sata2`, `sata3`, `sata4`, `sata5`, `efidisk0`
- **format** (`string`, optional): Target Format.
  - Values: `raw`, `qcow2`, `vmdk`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **storage** (`string`, format: `pve-storage-id`, required): Target storage.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/qemu/{vmid}/migrate`

**Get preconditions for migration.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **target** (`string`, format: `pve-node`, optional): Target node.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

- **allowed_nodes** (`array`, optional): List nodes allowed for offline migration, only passed if VM is offline
- **local_disks** (`array`, required): List local disks including CD-Rom, unsused and not referenced disks
- **local_resources** (`array`, required): List local resources e.g. pci, usb
- **not_allowed_nodes** (`object`, optional): List not allowed nodes with additional informations, only passed if VM is offline
- **running** (`boolean`, required): No description

---

### POST `/nodes/{node}/qemu/{vmid}/migrate`

**Migrate virtual machine. Creates a new migration task.**

**Parameters:**

- **bwlimit** (`integer`, optional): Override I/O bandwidth limit (in KiB/s).
  - Default: `migrate limit from datacenter or storage config`; Range: min=0
- **force** (`boolean`, optional): Allow to migrate VMs which use local devices. Only root may use this option.
- **migration_network** (`string`, format: `CIDR`, optional): CIDR of the (sub) network that is used for migration.
- **migration_type** (`string`, optional): Migration traffic is encrypted using an SSH tunnel by default. On secure, completely private networks this can be disabled to increase performance.
  - Values: `secure`, `insecure`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **online** (`boolean`, optional): Use online/live migration if VM is running. Ignored if VM is stopped.
- **target** (`string`, format: `pve-node`, required): Target node.
- **targetstorage** (`string`, format: `storagepair-list`, optional): Mapping from source to target storages. Providing only a single storage ID maps all source storages to that storage. Providing the special value '1' will map each source storage to itself.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1
- **with-local-disks** (`boolean`, optional): Enable live storage migration for local disk

**Returns:** `string`

---

### POST `/nodes/{node}/qemu/{vmid}/monitor`

**Execute Qemu monitor commands.**

**Permissions:** Sys.Modify is required for (sub)commands which are not read-only ('info *' and 'help')

**Parameters:**

- **command** (`string`, required): The monitor command.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### PUT `/nodes/{node}/qemu/{vmid}/resize`

**Extend volume size.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **disk** (`string`, required): The disk you want to resize.
  - Values: `ide0`, `ide1`, `ide2`, `ide3`, `scsi0`, `scsi1`, `scsi2`, `scsi3`, `scsi4`, `scsi5`, `scsi6`, `scsi7`, `scsi8`, `scsi9`, `scsi10`, `scsi11`, `scsi12`, `scsi13`, `scsi14`, `scsi15`, `scsi16`, `scsi17`, `scsi18`, `scsi19`, `scsi20`, `scsi21`, `scsi22`, `scsi23`, `scsi24`, `scsi25`, `scsi26`, `scsi27`, `scsi28`, `scsi29`, `scsi30`, `virtio0`, `virtio1`, `virtio2`, `virtio3`, `virtio4`, `virtio5`, `virtio6`, `virtio7`, `virtio8`, `virtio9`, `virtio10`, `virtio11`, `virtio12`, `virtio13`, `virtio14`, `virtio15`, `sata0`, `sata1`, `sata2`, `sata3`, `sata4`, `sata5`, `efidisk0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **size** (`string`, required): The new size. With the `+` sign the value is added to the actual size of the volume and without it, the value is taken as an absolute one. Shrinking disk size is not supported.
  - Pattern: `\+?\d+(\.\d+)?[KMGT]?`
- **skiplock** (`boolean`, optional): Ignore locks - only root is allowed to use this option.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/qemu/{vmid}/snapshot`

**List all snapshots.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### POST `/nodes/{node}/qemu/{vmid}/snapshot`

**Snapshot a VM.**

**Parameters:**

- **description** (`string`, optional): A textual description or comment.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1
- **vmstate** (`boolean`, optional): Save the vmstate

**Returns:** `string`

---

### GET `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}`

****

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `array`

---

### DELETE `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}`

**Delete a VM snapshot.**

**Parameters:**

- **force** (`boolean`, optional): For removal from config file, even if removing disk snapshots fails.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### GET `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/config`

**Get snapshot configuration**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `object`

---

### PUT `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/config`

**Update snapshot metadata.**

**Parameters:**

- **description** (`string`, optional): A textual description or comment.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### POST `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/rollback`

**Rollback VM state to specified snapshot.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **snapname** (`string`, format: `pve-configid`, required): The name of the snapshot.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---

### POST `/nodes/{node}/qemu/{vmid}/template`

**Create a Template.**

**Permissions:** You need 'VM.Allocate' permissions on /vms/{vmid}

**Parameters:**

- **disk** (`string`, optional): If you want to convert only 1 disk to base image.
  - Values: `ide0`, `ide1`, `ide2`, `ide3`, `scsi0`, `scsi1`, `scsi2`, `scsi3`, `scsi4`, `scsi5`, `scsi6`, `scsi7`, `scsi8`, `scsi9`, `scsi10`, `scsi11`, `scsi12`, `scsi13`, `scsi14`, `scsi15`, `scsi16`, `scsi17`, `scsi18`, `scsi19`, `scsi20`, `scsi21`, `scsi22`, `scsi23`, `scsi24`, `scsi25`, `scsi26`, `scsi27`, `scsi28`, `scsi29`, `scsi30`, `virtio0`, `virtio1`, `virtio2`, `virtio3`, `virtio4`, `virtio5`, `virtio6`, `virtio7`, `virtio8`, `virtio9`, `virtio10`, `virtio11`, `virtio12`, `virtio13`, `virtio14`, `virtio15`, `sata0`, `sata1`, `sata2`, `sata3`, `sata4`, `sata5`, `efidisk0`
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

---

### GET `/nodes/{node}/qemu/{vmid}/cloudinit/dump`

**Get automatically generated cloudinit config.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **type** (`string`, required): Config type.
  - Values: `user`, `network`, `meta`
- **vmid** (`integer`, format: `pve-vmid`, required): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `string`

---
