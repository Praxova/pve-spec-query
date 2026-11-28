# /nodes API

Node-level management endpoints.

## Sub-domains

- **[/nodes/{node}/qemu](qemu.md)**: 91 endpoints
- **[/nodes/{node}/cpu](cpu.md)**: 1 endpoints
- **[/nodes/{node}/lxc](lxc.md)**: 57 endpoints
- **[/nodes/{node}/ceph](ceph.md)**: 36 endpoints
- **[/nodes/{node}/vzdump](vzdump.md)**: 2 endpoints
- **[/nodes/{node}/services](services.md)**: 7 endpoints
- **[/nodes/{node}/subscription](subscription.md)**: 4 endpoints
- **[/nodes/{node}/network](network.md)**: 7 endpoints
- **[/nodes/{node}/tasks](tasks.md)**: 5 endpoints
- **[/nodes/{node}/scan](scan.md)**: 9 endpoints
- **[/nodes/{node}/hardware](hardware.md)**: 4 endpoints
- **[/nodes/{node}/storage](storage.md)**: 14 endpoints
- **[/nodes/{node}/disks](disks.md)**: 13 endpoints
- **[/nodes/{node}/apt](apt.md)**: 5 endpoints
- **[/nodes/{node}/firewall](firewall.md)**: 9 endpoints
- **[/nodes/{node}/replication](replication.md)**: 5 endpoints
- **[/nodes/{node}/certificates](certificates.md)**: 8 endpoints
- **[/nodes/{node}/config](config.md)**: 2 endpoints
- **[/nodes/{node}/sdn](sdn.md)**: 4 endpoints
- **[/nodes/{node}/version](version.md)**: 1 endpoints
- **[/nodes/{node}/status](status.md)**: 2 endpoints
- **[/nodes/{node}/netstat](netstat.md)**: 1 endpoints
- **[/nodes/{node}/execute](execute.md)**: 1 endpoints
- **[/nodes/{node}/wakeonlan](wakeonlan.md)**: 1 endpoints
- **[/nodes/{node}/rrd](rrd.md)**: 1 endpoints
- **[/nodes/{node}/rrddata](rrddata.md)**: 1 endpoints
- **[/nodes/{node}/syslog](syslog.md)**: 1 endpoints
- **[/nodes/{node}/journal](journal.md)**: 1 endpoints
- **[/nodes/{node}/vncshell](vncshell.md)**: 1 endpoints
- **[/nodes/{node}/termproxy](termproxy.md)**: 1 endpoints
- **[/nodes/{node}/vncwebsocket](vncwebsocket.md)**: 1 endpoints
- **[/nodes/{node}/spiceshell](spiceshell.md)**: 1 endpoints
- **[/nodes/{node}/dns](dns.md)**: 2 endpoints
- **[/nodes/{node}/time](time.md)**: 2 endpoints
- **[/nodes/{node}/aplinfo](aplinfo.md)**: 2 endpoints
- **[/nodes/{node}/report](report.md)**: 1 endpoints
- **[/nodes/{node}/startall](startall.md)**: 1 endpoints
- **[/nodes/{node}/stopall](stopall.md)**: 1 endpoints
- **[/nodes/{node}/migrateall](migrateall.md)**: 1 endpoints
- **[/nodes/{node}/hosts](hosts.md)**: 2 endpoints

## Node-level endpoints

### GET `/nodes/{node}`

**Node index.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`



## Cluster node listing

### GET `/nodes`

**Cluster node index.**

**Returns:** `array`
