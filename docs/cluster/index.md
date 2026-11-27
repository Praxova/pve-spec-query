# /cluster API

### GET `/cluster`

**Cluster index.**

**Returns:** `array`

---

### GET `/cluster/replication`

**List replication jobs.**

**Permissions:** Requires the VM.Audit permission on /vms/<vmid>.

**Returns:** `array`

---

### POST `/cluster/replication`

**Create a new replication job**

**Parameters:**

- **comment** (`string`, optional): Description.
- **disable** (`boolean`, optional): Flag to disable/deactivate the entry.
- **id** (`string`, format: `pve-replication-job-id`, required): Replication Job ID. The ID is composed of a Guest ID and a job number, separated by a hyphen, i.e. '<GUEST>-<JOBNUM>'.
  - Pattern: `[1-9][0-9]{2,8}-\d{1,9}`
- **rate** (`number`, optional): Rate limit in mbps (megabytes per second) as floating point number.
  - Range: min=1
- **remove_job** (`string`, optional): Mark the replication job for removal. The job will remove all local replication snapshots. When set to 'full', it also tries to remove replicated volumes on the target. The job then removes itself from the configuration file.
  - Values: `local`, `full`
- **schedule** (`string`, format: `pve-calendar-event`, optional): Storage replication schedule. The format is a subset of `systemd` calendar events.
  - Default: `*/15`
- **source** (`string`, format: `pve-node`, optional): Source of the replication.
- **target** (`string`, format: `pve-node`, required): Target node.
- **type** (`string`, required): Section type.
  - Values: `local`

---

### GET `/cluster/replication/{id}`

**Read replication job configuration.**

**Permissions:** Requires the VM.Audit permission on /vms/<vmid>.

**Parameters:**

- **id** (`string`, format: `pve-replication-job-id`, required): Replication Job ID. The ID is composed of a Guest ID and a job number, separated by a hyphen, i.e. '<GUEST>-<JOBNUM>'.
  - Pattern: `[1-9][0-9]{2,8}-\d{1,9}`

**Returns:** `object`

---

### PUT `/cluster/replication/{id}`

**Update replication job configuration.**

**Parameters:**

- **comment** (`string`, optional): Description.
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **disable** (`boolean`, optional): Flag to disable/deactivate the entry.
- **id** (`string`, format: `pve-replication-job-id`, required): Replication Job ID. The ID is composed of a Guest ID and a job number, separated by a hyphen, i.e. '<GUEST>-<JOBNUM>'.
  - Pattern: `[1-9][0-9]{2,8}-\d{1,9}`
- **rate** (`number`, optional): Rate limit in mbps (megabytes per second) as floating point number.
  - Range: min=1
- **remove_job** (`string`, optional): Mark the replication job for removal. The job will remove all local replication snapshots. When set to 'full', it also tries to remove replicated volumes on the target. The job then removes itself from the configuration file.
  - Values: `local`, `full`
- **schedule** (`string`, format: `pve-calendar-event`, optional): Storage replication schedule. The format is a subset of `systemd` calendar events.
  - Default: `*/15`
- **source** (`string`, format: `pve-node`, optional): Source of the replication.

---

### DELETE `/cluster/replication/{id}`

**Mark replication job for removal.**

**Parameters:**

- **force** (`boolean`, optional): Will remove the jobconfig entry, but will not cleanup.
  - Default: `0`
- **id** (`string`, format: `pve-replication-job-id`, required): Replication Job ID. The ID is composed of a Guest ID and a job number, separated by a hyphen, i.e. '<GUEST>-<JOBNUM>'.
  - Pattern: `[1-9][0-9]{2,8}-\d{1,9}`
- **keep** (`boolean`, optional): Keep replicated data at target (do not remove).
  - Default: `0`

---

### GET `/cluster/metrics`

**Metrics index.**

**Returns:** `array`

---

### GET `/cluster/metrics/server`

**List configured metric servers.**

**Returns:** `array`

---

### GET `/cluster/metrics/server/{id}`

**Read metric server configuration.**

**Parameters:**

- **id** (`string`, format: `pve-configid`, required): No description

**Returns:** `object`

---

### POST `/cluster/metrics/server/{id}`

**Create a new external metric server config**

**Parameters:**

- **disable** (`boolean`, optional): Flag to disable the plugin.
- **id** (`string`, format: `pve-configid`, required): The ID of the entry.
- **mtu** (`integer`, optional): MTU for metrics transmission over UDP
  - Default: `1500`; Range: min=512 max=65536
- **path** (`string`, format: `graphite-path`, optional): root graphite path (ex: proxmox.mycluster.mykey)
- **port** (`integer`, required): server network port
- **proto** (`string`, optional): Protocol to send graphite data. TCP or UDP (default)
  - Values: `udp`, `tcp`
- **server** (`string`, format: `address`, required): server dns name or IP address
- **timeout** (`integer`, optional): graphite TCP socket timeout (default=1)
  - Default: `1`; Range: min=0
- **type** (`string`, format: `pve-configid`, required): Plugin type.
  - Values: `graphite`, `influxdb`

---

### PUT `/cluster/metrics/server/{id}`

**Update metric server configuration.**

**Parameters:**

- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **disable** (`boolean`, optional): Flag to disable the plugin.
- **id** (`string`, format: `pve-configid`, required): The ID of the entry.
- **mtu** (`integer`, optional): MTU for metrics transmission over UDP
  - Default: `1500`; Range: min=512 max=65536
- **path** (`string`, format: `graphite-path`, optional): root graphite path (ex: proxmox.mycluster.mykey)
- **port** (`integer`, required): server network port
- **proto** (`string`, optional): Protocol to send graphite data. TCP or UDP (default)
  - Values: `udp`, `tcp`
- **server** (`string`, format: `address`, required): server dns name or IP address
- **timeout** (`integer`, optional): graphite TCP socket timeout (default=1)
  - Default: `1`; Range: min=0

---

### DELETE `/cluster/metrics/server/{id}`

**Remove Metric server.**

**Parameters:**

- **id** (`string`, format: `pve-configid`, required): No description

---

### GET `/cluster/config`

**Directory index.**

**Returns:** `array`

---

### POST `/cluster/config`

**Generate new cluster configuration. If no links given, default to local IP address as link0.**

**Parameters:**

- **clustername** (`string`, format: `pve-node`, required): The name of the cluster.
- **link[n]** (`string`, format: `{'address': {'default_key': 1, 'description': 'Hostname (or IP) of this corosync link address.', 'format': 'address', 'format_description': 'IP', 'type': 'string'}, 'priority': {'default': 0, 'description': "The priority for the link when knet is used in 'passive' mode (default). Lower value means higher priority. Only valid for cluster create, ignored on node add.", 'maximum': 255, 'minimum': 0, 'optional': 1, 'type': 'integer'}}`, optional): Address and priority information of a single corosync link. (up to 8 links supported; link0..link7)
- **nodeid** (`integer`, optional): Node id for this node.
  - Range: min=1
- **votes** (`integer`, optional): Number of votes for this node.
  - Range: min=1

**Returns:** `string`

---

### GET `/cluster/config/apiversion`

**Return the version of the cluster join API available on this node.**

**Returns:** `integer`

---

### GET `/cluster/config/nodes`

**Corosync node list.**

**Returns:** `array`

---

### POST `/cluster/config/nodes/{node}`

**Adds a node to the cluster configuration. This call is for internal use.**

**Parameters:**

- **apiversion** (`integer`, optional): The JOIN_API_VERSION of the new node.
- **force** (`boolean`, optional): Do not throw error if node already exists.
- **link[n]** (`string`, format: `{'address': {'default_key': 1, 'description': 'Hostname (or IP) of this corosync link address.', 'format': 'address', 'format_description': 'IP', 'type': 'string'}, 'priority': {'default': 0, 'description': "The priority for the link when knet is used in 'passive' mode (default). Lower value means higher priority. Only valid for cluster create, ignored on node add.", 'maximum': 255, 'minimum': 0, 'optional': 1, 'type': 'integer'}}`, optional): Address and priority information of a single corosync link. (up to 8 links supported; link0..link7)
- **new_node_ip** (`string`, format: `ip`, optional): IP Address of node to add. Used as fallback if no links are given.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **nodeid** (`integer`, optional): Node id for this node.
  - Range: min=1
- **votes** (`integer`, optional): Number of votes for this node
  - Range: min=0

**Returns:** `object`

- **corosync_authkey** (`string`, required): No description
- **corosync_conf** (`string`, required): No description
- **warnings** (`array`, required): No description

---

### DELETE `/cluster/config/nodes/{node}`

**Removes a node from the cluster configuration.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

---

### GET `/cluster/config/join`

**Get information needed to join this cluster over the connected node.**

**Parameters:**

- **node** (`string`, format: `pve-node`, optional): The node for which the joinee gets the nodeinfo. 
  - Default: `current connected node`

**Returns:** `object`

- **config_digest** (`string`, required): No description
- **nodelist** (`array`, required): No description
- **preferred_node** (`string`, format: `pve-node`, required): The cluster node name.
- **totem** (`object`, required): No description

---

### POST `/cluster/config/join`

**Joins this node into an existing cluster. If no links are given, default to IP resolved by node's hostname on single link (fallback fails for clusters with multiple links).**

**Parameters:**

- **fingerprint** (`string`, required): Certificate SHA 256 fingerprint.
  - Pattern: `([A-Fa-f0-9]{2}:){31}[A-Fa-f0-9]{2}`
- **force** (`boolean`, optional): Do not throw error if node already exists.
- **hostname** (`string`, required): Hostname (or IP) of an existing cluster member.
- **link[n]** (`string`, format: `{'address': {'default_key': 1, 'description': 'Hostname (or IP) of this corosync link address.', 'format': 'address', 'format_description': 'IP', 'type': 'string'}, 'priority': {'default': 0, 'description': "The priority for the link when knet is used in 'passive' mode (default). Lower value means higher priority. Only valid for cluster create, ignored on node add.", 'maximum': 255, 'minimum': 0, 'optional': 1, 'type': 'integer'}}`, optional): Address and priority information of a single corosync link. (up to 8 links supported; link0..link7)
- **nodeid** (`integer`, optional): Node id for this node.
  - Range: min=1
- **password** (`string`, required): Superuser (root) password of peer node.
- **votes** (`integer`, optional): Number of votes for this node
  - Range: min=0

**Returns:** `string`

---

### GET `/cluster/config/totem`

**Get corosync totem protocol settings.**

**Returns:** `object`

---

### GET `/cluster/config/qdevice`

**Get QDevice status**

**Returns:** `object`

---

### GET `/cluster/firewall`

**Directory index.**

**Returns:** `array`

---

### GET `/cluster/firewall/groups`

**List security groups.**

**Returns:** `array`

---

### POST `/cluster/firewall/groups`

**Create new security group.**

**Parameters:**

- **comment** (`string`, optional): No description
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **group** (`string`, required): Security Group name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **rename** (`string`, optional): Rename/update an existing security group. You can set 'rename' to the same value as 'name' to update the 'comment' of an existing group.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

---

### GET `/cluster/firewall/groups/{group}`

**List rules.**

**Parameters:**

- **group** (`string`, required): Security Group name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

**Returns:** `array`

---

### POST `/cluster/firewall/groups/{group}`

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
- **group** (`string`, required): Security Group name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **icmp-type** (`string`, format: `pve-fw-icmp-type-spec`, optional): Specify icmp-type. Only valid if proto equals 'icmp'.
- **iface** (`string`, format: `pve-iface`, optional): Network interface name. You have to use network configuration key names for VMs and containers ('net\d+'). Host related rules can use arbitrary strings.
- **log** (`string`, optional): Log level for firewall rule.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **macro** (`string`, optional): Use predefined standard macro.
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0
- **proto** (`string`, format: `pve-fw-protocol-spec`, optional): IP protocol. You can use protocol names ('tcp'/'udp') or simple numbers, as defined in '/etc/protocols'.
- **source** (`string`, format: `pve-fw-addr-spec`, optional): Restrict packet source address. This can refer to a single IP address, an IP set ('+ipsetname') or an IP alias definition. You can also specify an address range like '20.34.101.207-201.3.9.99', or a list of IP addresses and networks (entries are separated by comma). Please do not mix IPv4 and IPv6 addresses inside such lists.
- **sport** (`string`, format: `pve-fw-sport-spec`, optional): Restrict TCP/UDP source port. You can use service names or simple numbers (0-65535), as defined in '/etc/services'. Port ranges can be specified with '\d+:\d+', for example '80:85', and you can use comma separated list to match several ports or ranges.
- **type** (`string`, required): Rule type.
  - Values: `in`, `out`, `group`

---

### DELETE `/cluster/firewall/groups/{group}`

**Delete security group.**

**Parameters:**

- **group** (`string`, required): Security Group name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

---

### GET `/cluster/firewall/groups/{group}/{pos}`

**Get single rule data.**

**Parameters:**

- **group** (`string`, required): Security Group name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0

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

### PUT `/cluster/firewall/groups/{group}/{pos}`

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
- **group** (`string`, required): Security Group name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **icmp-type** (`string`, format: `pve-fw-icmp-type-spec`, optional): Specify icmp-type. Only valid if proto equals 'icmp'.
- **iface** (`string`, format: `pve-iface`, optional): Network interface name. You have to use network configuration key names for VMs and containers ('net\d+'). Host related rules can use arbitrary strings.
- **log** (`string`, optional): Log level for firewall rule.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **macro** (`string`, optional): Use predefined standard macro.
- **moveto** (`integer`, optional): Move rule to new position <moveto>. Other arguments are ignored.
  - Range: min=0
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0
- **proto** (`string`, format: `pve-fw-protocol-spec`, optional): IP protocol. You can use protocol names ('tcp'/'udp') or simple numbers, as defined in '/etc/protocols'.
- **source** (`string`, format: `pve-fw-addr-spec`, optional): Restrict packet source address. This can refer to a single IP address, an IP set ('+ipsetname') or an IP alias definition. You can also specify an address range like '20.34.101.207-201.3.9.99', or a list of IP addresses and networks (entries are separated by comma). Please do not mix IPv4 and IPv6 addresses inside such lists.
- **sport** (`string`, format: `pve-fw-sport-spec`, optional): Restrict TCP/UDP source port. You can use service names or simple numbers (0-65535), as defined in '/etc/services'. Port ranges can be specified with '\d+:\d+', for example '80:85', and you can use comma separated list to match several ports or ranges.
- **type** (`string`, optional): Rule type.
  - Values: `in`, `out`, `group`

---

### DELETE `/cluster/firewall/groups/{group}/{pos}`

**Delete rule.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **group** (`string`, required): Security Group name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0

---

### GET `/cluster/firewall/rules`

**List rules.**

**Returns:** `array`

---

### POST `/cluster/firewall/rules`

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
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0
- **proto** (`string`, format: `pve-fw-protocol-spec`, optional): IP protocol. You can use protocol names ('tcp'/'udp') or simple numbers, as defined in '/etc/protocols'.
- **source** (`string`, format: `pve-fw-addr-spec`, optional): Restrict packet source address. This can refer to a single IP address, an IP set ('+ipsetname') or an IP alias definition. You can also specify an address range like '20.34.101.207-201.3.9.99', or a list of IP addresses and networks (entries are separated by comma). Please do not mix IPv4 and IPv6 addresses inside such lists.
- **sport** (`string`, format: `pve-fw-sport-spec`, optional): Restrict TCP/UDP source port. You can use service names or simple numbers (0-65535), as defined in '/etc/services'. Port ranges can be specified with '\d+:\d+', for example '80:85', and you can use comma separated list to match several ports or ranges.
- **type** (`string`, required): Rule type.
  - Values: `in`, `out`, `group`

---

### GET `/cluster/firewall/rules/{pos}`

**Get single rule data.**

**Parameters:**

- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0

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

### PUT `/cluster/firewall/rules/{pos}`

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
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0
- **proto** (`string`, format: `pve-fw-protocol-spec`, optional): IP protocol. You can use protocol names ('tcp'/'udp') or simple numbers, as defined in '/etc/protocols'.
- **source** (`string`, format: `pve-fw-addr-spec`, optional): Restrict packet source address. This can refer to a single IP address, an IP set ('+ipsetname') or an IP alias definition. You can also specify an address range like '20.34.101.207-201.3.9.99', or a list of IP addresses and networks (entries are separated by comma). Please do not mix IPv4 and IPv6 addresses inside such lists.
- **sport** (`string`, format: `pve-fw-sport-spec`, optional): Restrict TCP/UDP source port. You can use service names or simple numbers (0-65535), as defined in '/etc/services'. Port ranges can be specified with '\d+:\d+', for example '80:85', and you can use comma separated list to match several ports or ranges.
- **type** (`string`, optional): Rule type.
  - Values: `in`, `out`, `group`

---

### DELETE `/cluster/firewall/rules/{pos}`

**Delete rule.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0

---

### GET `/cluster/firewall/ipset`

**List IPSets**

**Returns:** `array`

---

### POST `/cluster/firewall/ipset`

**Create new IPSet**

**Parameters:**

- **comment** (`string`, optional): No description
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **rename** (`string`, optional): Rename an existing IPSet. You can set 'rename' to the same value as 'name' to update the 'comment' of an existing IPSet.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

---

### GET `/cluster/firewall/ipset/{name}`

**List IPSet content**

**Parameters:**

- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

**Returns:** `array`

---

### POST `/cluster/firewall/ipset/{name}`

**Add IP or Network to IPSet.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDRorAlias`, required): Network/IP specification in CIDR format.
- **comment** (`string`, optional): No description
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **nomatch** (`boolean`, optional): No description

---

### DELETE `/cluster/firewall/ipset/{name}`

**Delete IPSet**

**Parameters:**

- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

---

### GET `/cluster/firewall/ipset/{name}/{cidr}`

**Read IP or Network settings from IPSet.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDRorAlias`, required): Network/IP specification in CIDR format.
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

**Returns:** `object`

---

### PUT `/cluster/firewall/ipset/{name}/{cidr}`

**Update IP or Network settings**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDRorAlias`, required): Network/IP specification in CIDR format.
- **comment** (`string`, optional): No description
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **nomatch** (`boolean`, optional): No description

---

### DELETE `/cluster/firewall/ipset/{name}/{cidr}`

**Remove IP or Network from IPSet.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDRorAlias`, required): Network/IP specification in CIDR format.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): IP set name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

---

### GET `/cluster/firewall/aliases`

**List aliases**

**Returns:** `array`

---

### POST `/cluster/firewall/aliases`

**Create IP or Network Alias.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDR`, required): Network/IP specification in CIDR format.
- **comment** (`string`, optional): No description
- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

---

### GET `/cluster/firewall/aliases/{name}`

**Read alias.**

**Parameters:**

- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

**Returns:** `object`

---

### PUT `/cluster/firewall/aliases/{name}`

**Update IP or Network alias.**

**Parameters:**

- **cidr** (`string`, format: `IPorCIDR`, required): Network/IP specification in CIDR format.
- **comment** (`string`, optional): No description
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`
- **rename** (`string`, optional): Rename an existing alias.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

---

### DELETE `/cluster/firewall/aliases/{name}`

**Remove IP or Network alias.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **name** (`string`, required): Alias name.
  - Pattern: `[A-Za-z][A-Za-z0-9\-\_]+`

---

### GET `/cluster/firewall/options`

**Get Firewall options.**

**Returns:** `object`

- **ebtables** (`boolean`, optional): Enable ebtables rules cluster wide.
  - Default: `1`
- **enable** (`integer`, optional): Enable or disable the firewall cluster wide.
  - Range: min=0
- **log_ratelimit** (`string`, format: `{'burst': {'default': 5, 'description': 'Initial burst of packages which will always get logged before the rate is applied', 'minimum': 0, 'optional': 1, 'type': 'integer'}, 'enable': {'default': '1', 'default_key': 1, 'description': 'Enable or disable log rate limiting', 'type': 'boolean'}, 'rate': {'default': '1/second', 'description': 'Frequency with which the burst bucket gets refilled', 'format_description': 'rate', 'optional': 1, 'pattern': '[1-9][0-9]*\\/(second|minute|hour|day)', 'type': 'string'}}`, optional): Log ratelimiting settings
- **policy_in** (`string`, optional): Input policy.
  - Values: `ACCEPT`, `REJECT`, `DROP`
- **policy_out** (`string`, optional): Output policy.
  - Values: `ACCEPT`, `REJECT`, `DROP`

---

### PUT `/cluster/firewall/options`

**Set Firewall options.**

**Parameters:**

- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **ebtables** (`boolean`, optional): Enable ebtables rules cluster wide.
  - Default: `1`
- **enable** (`integer`, optional): Enable or disable the firewall cluster wide.
  - Range: min=0
- **log_ratelimit** (`string`, format: `{'burst': {'default': 5, 'description': 'Initial burst of packages which will always get logged before the rate is applied', 'minimum': 0, 'optional': 1, 'type': 'integer'}, 'enable': {'default': '1', 'default_key': 1, 'description': 'Enable or disable log rate limiting', 'type': 'boolean'}, 'rate': {'default': '1/second', 'description': 'Frequency with which the burst bucket gets refilled', 'format_description': 'rate', 'optional': 1, 'pattern': '[1-9][0-9]*\\/(second|minute|hour|day)', 'type': 'string'}}`, optional): Log ratelimiting settings
- **policy_in** (`string`, optional): Input policy.
  - Values: `ACCEPT`, `REJECT`, `DROP`
- **policy_out** (`string`, optional): Output policy.
  - Values: `ACCEPT`, `REJECT`, `DROP`

---

### GET `/cluster/firewall/macros`

**List available macros**

**Returns:** `array`

---

### GET `/cluster/firewall/refs`

**Lists possible IPSet/Alias reference which are allowed in source/dest properties.**

**Parameters:**

- **type** (`string`, optional): Only list references of specified type.
  - Values: `alias`, `ipset`

**Returns:** `array`

---

### GET `/cluster/backup`

**List vzdump backup schedule.**

**Returns:** `array`

---

### POST `/cluster/backup`

**Create new vzdump backup job.**

**Permissions:** The 'tmpdir', 'dumpdir' and 'script' parameters are additionally restricted to the 'root@pam' user.

**Parameters:**

- **all** (`boolean`, optional): Backup all known guest systems on this host.
  - Default: `0`
- **bwlimit** (`integer`, optional): Limit I/O bandwidth (KBytes per second).
  - Default: `0`; Range: min=0
- **compress** (`string`, optional): Compress dump file.
  - Default: `0`; Values: `0`, `1`, `gzip`, `lzo`, `zstd`
- **dow** (`string`, format: `pve-day-of-week-list`, optional): Day of week selection.
  - Default: `mon,tue,wed,thu,fri,sat,sun`
- **dumpdir** (`string`, optional): Store resulting files to specified directory.
- **enabled** (`boolean`, optional): Enable or disable the job.
  - Default: `1`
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
- **starttime** (`string`, required): Job Start time.
  - Pattern: `\d{1,2}:\d{1,2}`
- **stdexcludes** (`boolean`, optional): Exclude temporary files and logs.
  - Default: `1`
- **stop** (`boolean`, optional): Stop running backup jobs on this host.
  - Default: `0`
- **stopwait** (`integer`, optional): Maximal time to wait until a guest system is stopped (minutes).
  - Default: `10`; Range: min=0
- **storage** (`string`, format: `pve-storage-id`, optional): Store resulting file to this storage.
- **tmpdir** (`string`, optional): Store temporary files to specified directory.
- **vmid** (`string`, format: `pve-vmid-list`, optional): The ID of the guest system you want to backup.
- **zstd** (`integer`, optional): Zstd threads. N=0 uses half of the available cores, N>0 uses N as thread count.
  - Default: `1`

---

### GET `/cluster/backup/{id}`

**Read vzdump backup job definition.**

**Parameters:**

- **id** (`string`, required): The job ID.

**Returns:** `object`

---

### PUT `/cluster/backup/{id}`

**Update vzdump backup job definition.**

**Permissions:** The 'tmpdir', 'dumpdir' and 'script' parameters are additionally restricted to the 'root@pam' user.

**Parameters:**

- **all** (`boolean`, optional): Backup all known guest systems on this host.
  - Default: `0`
- **bwlimit** (`integer`, optional): Limit I/O bandwidth (KBytes per second).
  - Default: `0`; Range: min=0
- **compress** (`string`, optional): Compress dump file.
  - Default: `0`; Values: `0`, `1`, `gzip`, `lzo`, `zstd`
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **dow** (`string`, format: `pve-day-of-week-list`, optional): Day of week selection.
- **dumpdir** (`string`, optional): Store resulting files to specified directory.
- **enabled** (`boolean`, optional): Enable or disable the job.
  - Default: `1`
- **exclude** (`string`, format: `pve-vmid-list`, optional): Exclude specified guest systems (assumes --all)
- **exclude-path** (`string`, format: `string-alist`, optional): Exclude certain files/directories (shell globs).
- **id** (`string`, required): The job ID.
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
- **starttime** (`string`, required): Job Start time.
  - Pattern: `\d{1,2}:\d{1,2}`
- **stdexcludes** (`boolean`, optional): Exclude temporary files and logs.
  - Default: `1`
- **stop** (`boolean`, optional): Stop running backup jobs on this host.
  - Default: `0`
- **stopwait** (`integer`, optional): Maximal time to wait until a guest system is stopped (minutes).
  - Default: `10`; Range: min=0
- **storage** (`string`, format: `pve-storage-id`, optional): Store resulting file to this storage.
- **tmpdir** (`string`, optional): Store temporary files to specified directory.
- **vmid** (`string`, format: `pve-vmid-list`, optional): The ID of the guest system you want to backup.
- **zstd** (`integer`, optional): Zstd threads. N=0 uses half of the available cores, N>0 uses N as thread count.
  - Default: `1`

---

### DELETE `/cluster/backup/{id}`

**Delete vzdump backup job definition.**

**Parameters:**

- **id** (`string`, required): The job ID.

---

### GET `/cluster/backup/{id}/included_volumes`

**Returns included guests and the backup status of their disks. Optimized to be used in ExtJS tree views.**

**Parameters:**

- **id** (`string`, required): The job ID.

**Returns:** `object`

- **children** (`array`, required): No description

---

### GET `/cluster/backupinfo`

**Stub, waits for future use.**

**Returns:** `string`

---

### GET `/cluster/backupinfo/not_backed_up`

**Shows all guests which are not covered by any backup job.**

**Returns:** `array`

---

### GET `/cluster/ha`

**Directory index.**

**Returns:** `array`

---

### GET `/cluster/ha/resources`

**List HA resources.**

**Parameters:**

- **type** (`string`, optional): Only list resources of specific type
  - Values: `ct`, `vm`

**Returns:** `array`

---

### POST `/cluster/ha/resources`

**Create a new HA resource.**

**Parameters:**

- **comment** (`string`, optional): Description.
- **group** (`string`, format: `pve-configid`, optional): The HA group identifier.
- **max_relocate** (`integer`, optional): Maximal number of service relocate tries when a service failes to start.
  - Default: `1`; Range: min=0
- **max_restart** (`integer`, optional): Maximal number of tries to restart the service on a node after its start failed.
  - Default: `1`; Range: min=0
- **sid** (`string`, format: `pve-ha-resource-or-vm-id`, required): HA resource ID. This consists of a resource type followed by a resource specific name, separated with colon (example: vm:100 / ct:100). For virtual machines and containers, you can simply use the VM or CT id as a shortcut (example: 100).
- **state** (`string`, optional): Requested resource state.
  - Default: `started`; Values: `started`, `stopped`, `enabled`, `disabled`, `ignored`
- **type** (`string`, optional): Resource type.
  - Values: `ct`, `vm`

---

### GET `/cluster/ha/resources/{sid}`

**Read resource configuration.**

**Parameters:**

- **sid** (`string`, format: `pve-ha-resource-or-vm-id`, required): HA resource ID. This consists of a resource type followed by a resource specific name, separated with colon (example: vm:100 / ct:100). For virtual machines and containers, you can simply use the VM or CT id as a shortcut (example: 100).

**Returns:** `object`

- **comment** (`string`, optional): Description.
- **digest** (`string`, required): Can be used to prevent concurrent modifications.
- **group** (`string`, format: `pve-configid`, optional): The HA group identifier.
- **max_relocate** (`integer`, optional): Maximal number of service relocate tries when a service failes to start.
- **max_restart** (`integer`, optional): Maximal number of tries to restart the service on a node after its start failed.
- **sid** (`string`, format: `pve-ha-resource-or-vm-id`, required): HA resource ID. This consists of a resource type followed by a resource specific name, separated with colon (example: vm:100 / ct:100). For virtual machines and containers, you can simply use the VM or CT id as a shortcut (example: 100).
- **state** (`string`, optional): Requested resource state.
  - Values: `started`, `stopped`, `enabled`, `disabled`, `ignored`
- **type** (`string`, required): The type of the resources.

---

### PUT `/cluster/ha/resources/{sid}`

**Update resource configuration.**

**Parameters:**

- **comment** (`string`, optional): Description.
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **group** (`string`, format: `pve-configid`, optional): The HA group identifier.
- **max_relocate** (`integer`, optional): Maximal number of service relocate tries when a service failes to start.
  - Default: `1`; Range: min=0
- **max_restart** (`integer`, optional): Maximal number of tries to restart the service on a node after its start failed.
  - Default: `1`; Range: min=0
- **sid** (`string`, format: `pve-ha-resource-or-vm-id`, required): HA resource ID. This consists of a resource type followed by a resource specific name, separated with colon (example: vm:100 / ct:100). For virtual machines and containers, you can simply use the VM or CT id as a shortcut (example: 100).
- **state** (`string`, optional): Requested resource state.
  - Default: `started`; Values: `started`, `stopped`, `enabled`, `disabled`, `ignored`

---

### DELETE `/cluster/ha/resources/{sid}`

**Delete resource configuration.**

**Parameters:**

- **sid** (`string`, format: `pve-ha-resource-or-vm-id`, required): HA resource ID. This consists of a resource type followed by a resource specific name, separated with colon (example: vm:100 / ct:100). For virtual machines and containers, you can simply use the VM or CT id as a shortcut (example: 100).

---

### POST `/cluster/ha/resources/{sid}/migrate`

**Request resource migration (online) to another node.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): Target node.
- **sid** (`string`, format: `pve-ha-resource-or-vm-id`, required): HA resource ID. This consists of a resource type followed by a resource specific name, separated with colon (example: vm:100 / ct:100). For virtual machines and containers, you can simply use the VM or CT id as a shortcut (example: 100).

---

### POST `/cluster/ha/resources/{sid}/relocate`

**Request resource relocatzion to another node. This stops the service on the old node, and restarts it on the target node.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): Target node.
- **sid** (`string`, format: `pve-ha-resource-or-vm-id`, required): HA resource ID. This consists of a resource type followed by a resource specific name, separated with colon (example: vm:100 / ct:100). For virtual machines and containers, you can simply use the VM or CT id as a shortcut (example: 100).

---

### GET `/cluster/ha/groups`

**Get HA groups.**

**Returns:** `array`

---

### POST `/cluster/ha/groups`

**Create a new HA group.**

**Parameters:**

- **comment** (`string`, optional): Description.
- **group** (`string`, format: `pve-configid`, required): The HA group identifier.
- **nodes** (`string`, format: `pve-ha-group-node-list`, required): List of cluster node names with optional priority.
- **nofailback** (`boolean`, optional): The CRM tries to run services on the node with the highest priority. If a node with higher priority comes online, the CRM migrates the service to that node. Enabling nofailback prevents that behavior.
  - Default: `0`
- **restricted** (`boolean`, optional): Resources bound to restricted groups may only run on nodes defined by the group.
  - Default: `0`
- **type** (`string`, optional): Group type.
  - Values: `group`

---

### GET `/cluster/ha/groups/{group}`

**Read ha group configuration.**

**Parameters:**

- **group** (`string`, format: `pve-configid`, required): The HA group identifier.

---

### PUT `/cluster/ha/groups/{group}`

**Update ha group configuration.**

**Parameters:**

- **comment** (`string`, optional): Description.
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **group** (`string`, format: `pve-configid`, required): The HA group identifier.
- **nodes** (`string`, format: `pve-ha-group-node-list`, optional): List of cluster node names with optional priority.
- **nofailback** (`boolean`, optional): The CRM tries to run services on the node with the highest priority. If a node with higher priority comes online, the CRM migrates the service to that node. Enabling nofailback prevents that behavior.
  - Default: `0`
- **restricted** (`boolean`, optional): Resources bound to restricted groups may only run on nodes defined by the group.
  - Default: `0`

---

### DELETE `/cluster/ha/groups/{group}`

**Delete ha group configuration.**

**Parameters:**

- **group** (`string`, format: `pve-configid`, required): The HA group identifier.

---

### GET `/cluster/ha/status`

**Directory index.**

**Returns:** `array`

---

### GET `/cluster/ha/status/current`

**Get HA manger status.**

**Returns:** `array`

---

### GET `/cluster/ha/status/manager_status`

**Get full HA manger status, including LRM status.**

**Returns:** `object`

---

### GET `/cluster/acme`

**ACMEAccount index.**

**Returns:** `array`

---

### GET `/cluster/acme/plugins`

**ACME plugin index.**

**Parameters:**

- **type** (`string`, optional): Only list ACME plugins of a specific type
  - Values: `dns`, `standalone`

**Returns:** `array`

---

### POST `/cluster/acme/plugins`

**Add ACME plugin configuration.**

**Parameters:**

- **api** (`string`, optional): API plugin name
  - Values: `acmedns`, `acmeproxy`, `active24`, `ad`, `ali`, `autodns`, `aws`, `azure`, `cf`, `clouddns`, `cloudns`, `cn`, `conoha`, `constellix`, `cx`, `cyon`, `da`, `ddnss`, `desec`, `df`, `dgon`, `dnsimple`, `do`, `doapi`, `domeneshop`, `dp`, `dpi`, `dreamhost`, `duckdns`, `durabledns`, `dyn`, `dynu`, `dynv6`, `easydns`, `euserv`, `exoscale`, `freedns`, `gandi_livedns`, `gcloud`, `gd`, `gdnsdk`, `he`, `hexonet`, `hostingde`, `infoblox`, `internetbs`, `inwx`, `ispconfig`, `jd`, `kas`, `kinghost`, `knot`, `leaseweb`, `lexicon`, `linode`, `linode_v4`, `loopia`, `lua`, `maradns`, `me`, `miab`, `misaka`, `myapi`, `mydevil`, `mydnsjp`, `namecheap`, `namecom`, `namesilo`, `nederhost`, `neodigit`, `netcup`, `nic`, `nsd`, `nsone`, `nsupdate`, `nw`, `one`, `online`, `openprovider`, `opnsense`, `ovh`, `pdns`, `pleskxml`, `pointhq`, `rackspace`, `rcode0`, `regru`, `schlundtech`, `selectel`, `servercow`, `tele3`, `ultra`, `unoeuro`, `variomedia`, `vscale`, `vultr`, `yandex`, `zilore`, `zone`, `zonomi`
- **data** (`string`, optional): DNS plugin data. (base64 encoded)
- **disable** (`boolean`, optional): Flag to disable the config.
- **id** (`string`, format: `pve-configid`, required): ACME Plugin ID name
- **nodes** (`string`, format: `pve-node-list`, optional): List of cluster node names.
- **type** (`string`, required): ACME challenge type.
  - Values: `dns`, `standalone`
- **validation-delay** (`integer`, optional): Extra delay in seconds to wait before requesting validation. Allows to cope with a long TTL of DNS records.
  - Default: `30`; Range: min=0 max=172800

---

### GET `/cluster/acme/plugins/{id}`

**Get ACME plugin configuration.**

**Parameters:**

- **id** (`string`, format: `pve-configid`, required): Unique identifier for ACME plugin instance.

**Returns:** `object`

---

### PUT `/cluster/acme/plugins/{id}`

**Update ACME plugin configuration.**

**Parameters:**

- **api** (`string`, optional): API plugin name
  - Values: `acmedns`, `acmeproxy`, `active24`, `ad`, `ali`, `autodns`, `aws`, `azure`, `cf`, `clouddns`, `cloudns`, `cn`, `conoha`, `constellix`, `cx`, `cyon`, `da`, `ddnss`, `desec`, `df`, `dgon`, `dnsimple`, `do`, `doapi`, `domeneshop`, `dp`, `dpi`, `dreamhost`, `duckdns`, `durabledns`, `dyn`, `dynu`, `dynv6`, `easydns`, `euserv`, `exoscale`, `freedns`, `gandi_livedns`, `gcloud`, `gd`, `gdnsdk`, `he`, `hexonet`, `hostingde`, `infoblox`, `internetbs`, `inwx`, `ispconfig`, `jd`, `kas`, `kinghost`, `knot`, `leaseweb`, `lexicon`, `linode`, `linode_v4`, `loopia`, `lua`, `maradns`, `me`, `miab`, `misaka`, `myapi`, `mydevil`, `mydnsjp`, `namecheap`, `namecom`, `namesilo`, `nederhost`, `neodigit`, `netcup`, `nic`, `nsd`, `nsone`, `nsupdate`, `nw`, `one`, `online`, `openprovider`, `opnsense`, `ovh`, `pdns`, `pleskxml`, `pointhq`, `rackspace`, `rcode0`, `regru`, `schlundtech`, `selectel`, `servercow`, `tele3`, `ultra`, `unoeuro`, `variomedia`, `vscale`, `vultr`, `yandex`, `zilore`, `zone`, `zonomi`
- **data** (`string`, optional): DNS plugin data. (base64 encoded)
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **disable** (`boolean`, optional): Flag to disable the config.
- **id** (`string`, format: `pve-configid`, required): ACME Plugin ID name
- **nodes** (`string`, format: `pve-node-list`, optional): List of cluster node names.
- **validation-delay** (`integer`, optional): Extra delay in seconds to wait before requesting validation. Allows to cope with a long TTL of DNS records.
  - Default: `30`; Range: min=0 max=172800

---

### DELETE `/cluster/acme/plugins/{id}`

**Delete ACME plugin configuration.**

**Parameters:**

- **id** (`string`, format: `pve-configid`, required): Unique identifier for ACME plugin instance.

---

### GET `/cluster/acme/account`

**ACMEAccount index.**

**Returns:** `array`

---

### POST `/cluster/acme/account`

**Register a new ACME account with CA.**

**Parameters:**

- **contact** (`string`, format: `email-list`, required): Contact email addresses.
- **directory** (`string`, optional): URL of ACME CA directory endpoint.
  - Default: `https://acme-v02.api.letsencrypt.org/directory`; Pattern: `^https?://.*`
- **name** (`string`, format: `pve-configid`, optional): ACME account config file name.
  - Default: `default`
- **tos_url** (`string`, optional): URL of CA TermsOfService - setting this indicates agreement.

**Returns:** `string`

---

### GET `/cluster/acme/account/{name}`

**Return existing ACME account information.**

**Parameters:**

- **name** (`string`, format: `pve-configid`, optional): ACME account config file name.
  - Default: `default`

**Returns:** `object`

- **account** (`object`, optional): No description
- **directory** (`string`, optional): URL of ACME CA directory endpoint.
  - Pattern: `^https?://.*`
- **location** (`string`, optional): No description
- **tos** (`string`, optional): No description

---

### PUT `/cluster/acme/account/{name}`

**Update existing ACME account information with CA. Note: not specifying any new account information triggers a refresh.**

**Parameters:**

- **contact** (`string`, format: `email-list`, optional): Contact email addresses.
- **name** (`string`, format: `pve-configid`, optional): ACME account config file name.
  - Default: `default`

**Returns:** `string`

---

### DELETE `/cluster/acme/account/{name}`

**Deactivate existing ACME account at CA.**

**Parameters:**

- **name** (`string`, format: `pve-configid`, optional): ACME account config file name.
  - Default: `default`

**Returns:** `string`

---

### GET `/cluster/acme/tos`

**Retrieve ACME TermsOfService URL from CA.**

**Parameters:**

- **directory** (`string`, optional): URL of ACME CA directory endpoint.
  - Default: `https://acme-v02.api.letsencrypt.org/directory`; Pattern: `^https?://.*`

**Returns:** `string`

---

### GET `/cluster/acme/directories`

**Get named known ACME directory endpoints.**

**Returns:** `array`

---

### GET `/cluster/acme/challenge-schema`

**Get schema of ACME challenge types.**

**Returns:** `array`

---

### GET `/cluster/ceph`

**Cluster ceph index.**

**Returns:** `array`

---

### GET `/cluster/ceph/metadata`

**Get ceph metadata.**

**Parameters:**

- **scope** (`string`, optional): No description
  - Default: `all`; Values: `all`, `versions`

**Returns:** `object`

---

### GET `/cluster/ceph/status`

**Get ceph status.**

**Returns:** `object`

---

### GET `/cluster/ceph/flags`

**get the status of all ceph flags**

**Returns:** `array`

---

### PUT `/cluster/ceph/flags`

**Set/Unset multiple ceph flags at once.**

**Parameters:**

- **nobackfill** (`boolean`, optional): Backfilling of PGs is suspended.
- **nodeep-scrub** (`boolean`, optional): Deep Scrubbing is disabled.
- **nodown** (`boolean`, optional): OSD failure reports are being ignored, such that the monitors will not mark OSDs down.
- **noin** (`boolean`, optional): OSDs that were previously marked out will not be marked back in when they start.
- **noout** (`boolean`, optional): OSDs will not automatically be marked out after the configured interval.
- **norebalance** (`boolean`, optional): Rebalancing of PGs is suspended.
- **norecover** (`boolean`, optional): Recovery of PGs is suspended.
- **noscrub** (`boolean`, optional): Scrubbing is disabled.
- **notieragent** (`boolean`, optional): Cache tiering activity is suspended.
- **noup** (`boolean`, optional): OSDs are not allowed to start.
- **pause** (`boolean`, optional): Pauses read and writes.

**Returns:** `string`

---

### GET `/cluster/ceph/flags/{flag}`

**Get the status of a specific ceph flag.**

**Parameters:**

- **flag** (`string`, required): The name of the flag name to get.
  - Values: `nobackfill`, `nodeep-scrub`, `nodown`, `noin`, `noout`, `norebalance`, `norecover`, `noscrub`, `notieragent`, `noup`, `pause`

**Returns:** `boolean`

---

### PUT `/cluster/ceph/flags/{flag}`

**Set or clear (unset) a specific ceph flag**

**Parameters:**

- **flag** (`string`, required): The ceph flag to update
  - Values: `nobackfill`, `nodeep-scrub`, `nodown`, `noin`, `noout`, `norebalance`, `norecover`, `noscrub`, `notieragent`, `noup`, `pause`
- **value** (`boolean`, required): The new value of the flag

---

### GET `/cluster/sdn`

**Directory index.**

**Returns:** `array`

---

### PUT `/cluster/sdn`

**Apply sdn controller changes && reload.**

**Returns:** `string`

---

### GET `/cluster/sdn/vnets`

**SDN vnets index.**

**Permissions:** Only list entries where you have 'SDN.Audit' or 'SDN.Allocate' permissions on '/sdn/vnets/<vnet>'

**Returns:** `array`

---

### POST `/cluster/sdn/vnets`

**Create a new sdn vnet object.**

**Parameters:**

- **alias** (`string`, optional): alias name of the vnet
- **ipv4** (`string`, format: `CIDRv4`, optional): Anycast router ipv4 address.
- **ipv6** (`string`, format: `CIDRv6`, optional): Anycast router ipv6 address.
- **mac** (`string`, format: `mac-addr`, optional): Anycast router mac address
- **tag** (`integer`, optional): vlan or vxlan id
- **type** (`string`, optional): Type
  - Values: `vnet`
- **vlanaware** (`boolean`, optional): Allow vm VLANs to pass through this vnet.
- **vnet** (`string`, format: `pve-sdn-vnet-id`, required): The SDN vnet object identifier.
- **zone** (`string`, required): zone id

---

### GET `/cluster/sdn/vnets/{vnet}`

**Read sdn vnet configuration.**

**Parameters:**

- **vnet** (`string`, format: `pve-sdn-vnet-id`, required): The SDN vnet object identifier.

**Returns:** `object`

---

### PUT `/cluster/sdn/vnets/{vnet}`

**Update sdn vnet object configuration.**

**Parameters:**

- **alias** (`string`, optional): alias name of the vnet
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **ipv4** (`string`, format: `CIDRv4`, optional): Anycast router ipv4 address.
- **ipv6** (`string`, format: `CIDRv6`, optional): Anycast router ipv6 address.
- **mac** (`string`, format: `mac-addr`, optional): Anycast router mac address
- **tag** (`integer`, optional): vlan or vxlan id
- **vlanaware** (`boolean`, optional): Allow vm VLANs to pass through this vnet.
- **vnet** (`string`, format: `pve-sdn-vnet-id`, required): The SDN vnet object identifier.
- **zone** (`string`, optional): zone id

---

### DELETE `/cluster/sdn/vnets/{vnet}`

**Delete sdn vnet object configuration.**

**Parameters:**

- **vnet** (`string`, format: `pve-sdn-vnet-id`, required): The SDN vnet object identifier.

---

### GET `/cluster/sdn/zones`

**SDN zones index.**

**Permissions:** Only list entries where you have 'SDN.Audit' or 'SDN.Allocate' permissions on '/sdn/zones/<zone>'

**Parameters:**

- **type** (`string`, optional): Only list sdn zones of specific type
  - Values: `evpn`, `faucet`, `qinq`, `simple`, `vlan`, `vxlan`

**Returns:** `array`

---

### POST `/cluster/sdn/zones`

**Create a new sdn zone object.**

**Parameters:**

- **bridge** (`string`, optional): No description
- **controller** (`string`, optional): Frr router name
- **dp-id** (`integer`, optional): Faucet dataplane id
- **mtu** (`integer`, optional): MTU
- **nodes** (`string`, format: `pve-node-list`, optional): List of cluster node names.
- **peers** (`string`, format: `ip-list`, optional): peers address list.
- **tag** (`integer`, optional): Service-VLAN Tag
  - Range: min=0
- **type** (`string`, format: `pve-configid`, required): Plugin type.
  - Values: `evpn`, `faucet`, `qinq`, `simple`, `vlan`, `vxlan`
- **vlan-protocol** (`string`, optional): No description
  - Default: `802.1q`; Values: `802.1q`, `802.1ad`
- **vrf-vxlan** (`integer`, optional): l3vni.
- **zone** (`string`, format: `pve-sdn-zone-id`, required): The SDN zone object identifier.

---

### GET `/cluster/sdn/zones/{zone}`

**Read sdn zone configuration.**

**Parameters:**

- **zone** (`string`, format: `pve-sdn-zone-id`, required): The SDN zone object identifier.

**Returns:** `object`

---

### PUT `/cluster/sdn/zones/{zone}`

**Update sdn zone object configuration.**

**Parameters:**

- **bridge** (`string`, optional): No description
- **controller** (`string`, optional): Frr router name
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **dp-id** (`integer`, optional): Faucet dataplane id
- **mtu** (`integer`, optional): MTU
- **nodes** (`string`, format: `pve-node-list`, optional): List of cluster node names.
- **peers** (`string`, format: `ip-list`, optional): peers address list.
- **tag** (`integer`, optional): Service-VLAN Tag
  - Range: min=0
- **vlan-protocol** (`string`, optional): No description
  - Default: `802.1q`; Values: `802.1q`, `802.1ad`
- **vrf-vxlan** (`integer`, optional): l3vni.
- **zone** (`string`, format: `pve-sdn-zone-id`, required): The SDN zone object identifier.

---

### DELETE `/cluster/sdn/zones/{zone}`

**Delete sdn zone object configuration.**

**Parameters:**

- **zone** (`string`, format: `pve-sdn-zone-id`, required): The SDN zone object identifier.

---

### GET `/cluster/sdn/controllers`

**SDN controllers index.**

**Permissions:** Only list entries where you have 'SDN.Audit' or 'SDN.Allocate' permissions on '/sdn/controllers/<controller>'

**Parameters:**

- **type** (`string`, optional): Only list sdn controllers of specific type
  - Values: `evpn`, `faucet`

**Returns:** `array`

---

### POST `/cluster/sdn/controllers`

**Create a new sdn controller object.**

**Parameters:**

- **asn** (`integer`, optional): autonomous system number
- **controller** (`string`, format: `pve-sdn-controller-id`, required): The SDN controller object identifier.
- **gateway-external-peers** (`string`, format: `ip-list`, optional): upstream bgp peers address list.
- **gateway-nodes** (`string`, format: `pve-node-list`, optional): List of cluster node names.
- **peers** (`string`, format: `ip-list`, optional): peers address list.
- **type** (`string`, format: `pve-configid`, required): Plugin type.
  - Values: `evpn`, `faucet`

---

### GET `/cluster/sdn/controllers/{controller}`

**Read sdn controller configuration.**

**Parameters:**

- **controller** (`string`, format: `pve-sdn-controller-id`, required): The SDN controller object identifier.

**Returns:** `object`

---

### PUT `/cluster/sdn/controllers/{controller}`

**Update sdn controller object configuration.**

**Parameters:**

- **asn** (`integer`, optional): autonomous system number
- **controller** (`string`, format: `pve-sdn-controller-id`, required): The SDN controller object identifier.
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **gateway-external-peers** (`string`, format: `ip-list`, optional): upstream bgp peers address list.
- **gateway-nodes** (`string`, format: `pve-node-list`, optional): List of cluster node names.
- **peers** (`string`, format: `ip-list`, optional): peers address list.

---

### DELETE `/cluster/sdn/controllers/{controller}`

**Delete sdn controller object configuration.**

**Parameters:**

- **controller** (`string`, format: `pve-sdn-controller-id`, required): The SDN controller object identifier.

---

### GET `/cluster/log`

**Read cluster log**

**Parameters:**

- **max** (`integer`, optional): Maximum number of entries.
  - Range: min=1

**Returns:** `array`

---

### GET `/cluster/resources`

**Resources index (cluster wide).**

**Parameters:**

- **type** (`string`, optional): No description
  - Values: `vm`, `storage`, `node`, `sdn`

**Returns:** `array`

---

### GET `/cluster/tasks`

**List recent tasks (cluster wide).**

**Returns:** `array`

---

### GET `/cluster/options`

**Get datacenter options.**

**Returns:** `object`

---

### PUT `/cluster/options`

**Set datacenter options.**

**Parameters:**

- **bwlimit** (`string`, format: `{'clone': {'description': 'bandwidth limit in KiB/s for cloning disks', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'default': {'description': 'default bandwidth limit in KiB/s', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'migration': {'description': 'bandwidth limit in KiB/s for migrating guests (including moving local disks)', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'move': {'description': 'bandwidth limit in KiB/s for moving disks', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}, 'restore': {'description': 'bandwidth limit in KiB/s for restoring guests from backups', 'format_description': 'LIMIT', 'minimum': '0', 'optional': 1, 'type': 'number'}}`, optional): Set bandwidth/io limits various operations.
- **console** (`string`, optional): Select the default Console viewer. You can either use the builtin java applet (VNC; deprecated and maps to html5), an external virt-viewer comtatible application (SPICE), an HTML5 based vnc viewer (noVNC), or an HTML5 based console client (xtermjs). If the selected viewer is not available (e.g. SPICE not activated for the VM), the fallback is noVNC.
  - Values: `applet`, `vv`, `html5`, `xtermjs`
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **email_from** (`string`, format: `email-opt`, optional): Specify email address to send notification from (default is root@$hostname)
- **fencing** (`string`, optional): Set the fencing mode of the HA cluster. Hardware mode needs a valid configuration of fence devices in /etc/pve/ha/fence.cfg. With both all two modes are used.

WARNING: 'hardware' and 'both' are EXPERIMENTAL & WIP
  - Default: `watchdog`; Values: `watchdog`, `hardware`, `both`
- **ha** (`string`, format: `{'shutdown_policy': {'default': 'conditional', 'description': "The policy for HA services on node shutdown. 'freeze' disables auto-recovery, 'failover' ensures recovery, 'conditional' recovers on poweroff and freezes on reboot. 'migrate' will migrate running services to other nodes, if possible. With 'freeze' or 'failover', HA Services will always get stopped first on shutdown.", 'enum': ['freeze', 'failover', 'conditional', 'migrate'], 'type': 'string', 'verbose_description': "Describes the policy for handling HA services on poweroff or reboot of a node. Freeze will always freeze services which are still located on the node on shutdown, those services won't be recovered by the HA manager. Failover will not mark the services as frozen and thus the services will get recovered to other nodes, if the shutdown node does not come up again quickly (< 1min). 'conditional' chooses automatically depending on the type of shutdown, i.e., on a reboot the service will be frozen but on a poweroff the service will stay as is, and thus get recovered after about 2 minutes. Migrate will try to move all running services to another node when a reboot or shutdown was triggered. The poweroff process will only continue once no running services are located on the node anymore. If the node comes up again, the service will be moved back to the previously powered-off node, at least if no other migration, reloaction or recovery took place."}}`, optional): Cluster wide HA settings.
- **http_proxy** (`string`, optional): Specify external http proxy which is used for downloads (example: 'http://username:password@host:port/')
  - Pattern: `http://.*`
- **keyboard** (`string`, optional): Default keybord layout for vnc server.
  - Values: `de`, `de-ch`, `da`, `en-gb`, `en-us`, `es`, `fi`, `fr`, `fr-be`, `fr-ca`, `fr-ch`, `hu`, `is`, `it`, `ja`, `lt`, `mk`, `nl`, `no`, `pl`, `pt`, `pt-br`, `sv`, `sl`, `tr`
- **language** (`string`, optional): Default GUI language.
  - Values: `ca`, `da`, `de`, `en`, `es`, `eu`, `fa`, `fr`, `he`, `it`, `ja`, `nb`, `nn`, `pl`, `pt_BR`, `ru`, `sl`, `sv`, `tr`, `zh_CN`, `zh_TW`
- **mac_prefix** (`string`, format: `mac-prefix`, optional): Prefix for autogenerated MAC addresses.
- **max_workers** (`integer`, optional): Defines how many workers (per node) are maximal started  on actions like 'stopall VMs' or task from the ha-manager.
  - Range: min=1
- **migration** (`string`, format: `{'network': {'description': 'CIDR of the (sub) network that is used for migration.', 'format': 'CIDR', 'format_description': 'CIDR', 'optional': 1, 'type': 'string'}, 'type': {'default': 'secure', 'default_key': 1, 'description': 'Migration traffic is encrypted using an SSH tunnel by default. On secure, completely private networks this can be disabled to increase performance.', 'enum': ['secure', 'insecure'], 'type': 'string'}}`, optional): For cluster wide migration settings.
- **migration_unsecure** (`boolean`, optional): Migration is secure using SSH tunnel by default. For secure private networks you can disable it to speed up migration. Deprecated, use the 'migration' property instead!
- **u2f** (`string`, format: `{'appid': {'description': 'U2F AppId URL override. Defaults to the origin.', 'format_description': 'APPID', 'optional': 1, 'type': 'string'}, 'origin': {'description': 'U2F Origin override. Mostly useful for single nodes with a single URL.', 'format_description': 'URL', 'optional': 1, 'type': 'string'}}`, optional): u2f

---

### GET `/cluster/status`

**Get cluster status information.**

**Returns:** `array`

---

### GET `/cluster/nextid`

**Get next free VMID. If you pass an VMID it will raise an error if the ID is already used.**

**Parameters:**

- **vmid** (`integer`, format: `pve-vmid`, optional): The (unique) ID of the VM.
  - Range: min=1

**Returns:** `integer`

---
