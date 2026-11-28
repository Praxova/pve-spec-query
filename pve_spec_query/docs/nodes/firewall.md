# /nodes/{node}/firewall

### GET `/nodes/{node}/firewall`

**Directory index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/firewall/rules`

**List rules.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### POST `/nodes/{node}/firewall/rules`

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

---

### GET `/nodes/{node}/firewall/rules/{pos}`

**Get single rule data.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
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

### PUT `/nodes/{node}/firewall/rules/{pos}`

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

---

### DELETE `/nodes/{node}/firewall/rules/{pos}`

**Delete rule.**

**Parameters:**

- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **pos** (`integer`, optional): Update rule at position <pos>.
  - Range: min=0

---

### GET `/nodes/{node}/firewall/options`

**Get host firewall options.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

- **enable** (`boolean`, optional): Enable host firewall rules.
- **log_level_in** (`string`, optional): Log level for incoming traffic.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **log_level_out** (`string`, optional): Log level for outgoing traffic.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **log_nf_conntrack** (`boolean`, optional): Enable logging of conntrack information.
  - Default: `0`
- **ndp** (`boolean`, optional): Enable NDP (Neighbor Discovery Protocol).
  - Default: `0`
- **nf_conntrack_allow_invalid** (`boolean`, optional): Allow invalid packets on connection tracking.
  - Default: `0`
- **nf_conntrack_max** (`integer`, optional): Maximum number of tracked connections.
  - Default: `262144`; Range: min=32768
- **nf_conntrack_tcp_timeout_established** (`integer`, optional): Conntrack established timeout.
  - Default: `432000`; Range: min=7875
- **nf_conntrack_tcp_timeout_syn_recv** (`integer`, optional): Conntrack syn recv timeout.
  - Default: `60`; Range: min=30 max=60
- **nosmurfs** (`boolean`, optional): Enable SMURFS filter.
- **protection_synflood** (`boolean`, optional): Enable synflood protection
  - Default: `0`
- **protection_synflood_burst** (`integer`, optional): Synflood protection rate burst by ip src.
  - Default: `1000`
- **protection_synflood_rate** (`integer`, optional): Synflood protection rate syn/sec by ip src.
  - Default: `200`
- **smurf_log_level** (`string`, optional): Log level for SMURFS filter.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **tcp_flags_log_level** (`string`, optional): Log level for illegal tcp flags filter.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **tcpflags** (`boolean`, optional): Filter illegal combinations of TCP flags.
  - Default: `0`

---

### PUT `/nodes/{node}/firewall/options`

**Set Firewall options.**

**Parameters:**

- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **enable** (`boolean`, optional): Enable host firewall rules.
- **log_level_in** (`string`, optional): Log level for incoming traffic.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **log_level_out** (`string`, optional): Log level for outgoing traffic.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **log_nf_conntrack** (`boolean`, optional): Enable logging of conntrack information.
  - Default: `0`
- **ndp** (`boolean`, optional): Enable NDP (Neighbor Discovery Protocol).
  - Default: `0`
- **nf_conntrack_allow_invalid** (`boolean`, optional): Allow invalid packets on connection tracking.
  - Default: `0`
- **nf_conntrack_max** (`integer`, optional): Maximum number of tracked connections.
  - Default: `262144`; Range: min=32768
- **nf_conntrack_tcp_timeout_established** (`integer`, optional): Conntrack established timeout.
  - Default: `432000`; Range: min=7875
- **nf_conntrack_tcp_timeout_syn_recv** (`integer`, optional): Conntrack syn recv timeout.
  - Default: `60`; Range: min=30 max=60
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **nosmurfs** (`boolean`, optional): Enable SMURFS filter.
- **protection_synflood** (`boolean`, optional): Enable synflood protection
  - Default: `0`
- **protection_synflood_burst** (`integer`, optional): Synflood protection rate burst by ip src.
  - Default: `1000`
- **protection_synflood_rate** (`integer`, optional): Synflood protection rate syn/sec by ip src.
  - Default: `200`
- **smurf_log_level** (`string`, optional): Log level for SMURFS filter.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **tcp_flags_log_level** (`string`, optional): Log level for illegal tcp flags filter.
  - Values: `emerg`, `alert`, `crit`, `err`, `warning`, `notice`, `info`, `debug`, `nolog`
- **tcpflags** (`boolean`, optional): Filter illegal combinations of TCP flags.
  - Default: `0`

---

### GET `/nodes/{node}/firewall/log`

**Read firewall log**

**Parameters:**

- **limit** (`integer`, optional): No description
  - Range: min=0
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **start** (`integer`, optional): No description
  - Range: min=0

**Returns:** `array`

---
