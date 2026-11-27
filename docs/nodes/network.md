# /nodes/{node}/network

### GET `/nodes/{node}/network`

**List available networks**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **type** (`string`, optional): Only list specific interface types.
  - Values: `bridge`, `bond`, `eth`, `alias`, `vlan`, `OVSBridge`, `OVSBond`, `OVSPort`, `OVSIntPort`, `any_bridge`

**Returns:** `array`

---

### POST `/nodes/{node}/network`

**Create network device configuration**

**Parameters:**

- **address** (`string`, format: `ipv4`, optional): IP address.
- **address6** (`string`, format: `ipv6`, optional): IP address.
- **autostart** (`boolean`, optional): Automatically start interface on boot.
- **bond-primary** (`string`, format: `pve-iface`, optional): Specify the primary interface for active-backup bond.
- **bond_mode** (`string`, optional): Bonding mode.
  - Values: `balance-rr`, `active-backup`, `balance-xor`, `broadcast`, `802.3ad`, `balance-tlb`, `balance-alb`, `balance-slb`, `lacp-balance-slb`, `lacp-balance-tcp`
- **bond_xmit_hash_policy** (`string`, optional): Selects the transmit hash policy to use for slave selection in balance-xor and 802.3ad modes.
  - Values: `layer2`, `layer2+3`, `layer3+4`
- **bridge_ports** (`string`, format: `pve-iface-list`, optional): Specify the interfaces you want to add to your bridge.
- **bridge_vlan_aware** (`boolean`, optional): Enable bridge vlan support.
- **cidr** (`string`, format: `CIDRv4`, optional): IPv4 CIDR.
- **cidr6** (`string`, format: `CIDRv6`, optional): IPv6 CIDR.
- **comments** (`string`, optional): Comments
- **comments6** (`string`, optional): Comments
- **gateway** (`string`, format: `ipv4`, optional): Default gateway address.
- **gateway6** (`string`, format: `ipv6`, optional): Default ipv6 gateway address.
- **iface** (`string`, format: `pve-iface`, required): Network interface name.
- **mtu** (`integer`, optional): MTU.
  - Range: min=1280 max=65520
- **netmask** (`string`, format: `ipv4mask`, optional): Network mask.
- **netmask6** (`integer`, optional): Network mask.
  - Range: min=0 max=128
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **ovs_bonds** (`string`, format: `pve-iface-list`, optional): Specify the interfaces used by the bonding device.
- **ovs_bridge** (`string`, format: `pve-iface`, optional): The OVS bridge associated with a OVS port. This is required when you create an OVS port.
- **ovs_options** (`string`, optional): OVS interface options.
- **ovs_ports** (`string`, format: `pve-iface-list`, optional): Specify the interfaces you want to add to your bridge.
- **ovs_tag** (`integer`, optional): Specify a VLan tag (used by OVSPort, OVSIntPort, OVSBond)
  - Range: min=1 max=4094
- **slaves** (`string`, format: `pve-iface-list`, optional): Specify the interfaces used by the bonding device.
- **type** (`string`, required): Network interface type
  - Values: `bridge`, `bond`, `eth`, `alias`, `vlan`, `OVSBridge`, `OVSBond`, `OVSPort`, `OVSIntPort`, `unknown`
- **vlan-id** (`integer`, optional): vlan-id for a custom named vlan interface (ifupdown2 only).
  - Range: min=1 max=4094
- **vlan-raw-device** (`string`, format: `pve-iface`, optional): Specify the raw interface for the vlan interface.

---

### PUT `/nodes/{node}/network`

**Reload network configuration**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `string`

---

### DELETE `/nodes/{node}/network`

**Revert network configuration changes.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

---

### GET `/nodes/{node}/network/{iface}`

**Read network device configuration**

**Parameters:**

- **iface** (`string`, format: `pve-iface`, required): Network interface name.
- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `object`

- **method** (`string`, required): No description
- **type** (`string`, required): No description

---

### PUT `/nodes/{node}/network/{iface}`

**Update network device configuration**

**Parameters:**

- **address** (`string`, format: `ipv4`, optional): IP address.
- **address6** (`string`, format: `ipv6`, optional): IP address.
- **autostart** (`boolean`, optional): Automatically start interface on boot.
- **bond-primary** (`string`, format: `pve-iface`, optional): Specify the primary interface for active-backup bond.
- **bond_mode** (`string`, optional): Bonding mode.
  - Values: `balance-rr`, `active-backup`, `balance-xor`, `broadcast`, `802.3ad`, `balance-tlb`, `balance-alb`, `balance-slb`, `lacp-balance-slb`, `lacp-balance-tcp`
- **bond_xmit_hash_policy** (`string`, optional): Selects the transmit hash policy to use for slave selection in balance-xor and 802.3ad modes.
  - Values: `layer2`, `layer2+3`, `layer3+4`
- **bridge_ports** (`string`, format: `pve-iface-list`, optional): Specify the interfaces you want to add to your bridge.
- **bridge_vlan_aware** (`boolean`, optional): Enable bridge vlan support.
- **cidr** (`string`, format: `CIDRv4`, optional): IPv4 CIDR.
- **cidr6** (`string`, format: `CIDRv6`, optional): IPv6 CIDR.
- **comments** (`string`, optional): Comments
- **comments6** (`string`, optional): Comments
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **gateway** (`string`, format: `ipv4`, optional): Default gateway address.
- **gateway6** (`string`, format: `ipv6`, optional): Default ipv6 gateway address.
- **iface** (`string`, format: `pve-iface`, required): Network interface name.
- **mtu** (`integer`, optional): MTU.
  - Range: min=1280 max=65520
- **netmask** (`string`, format: `ipv4mask`, optional): Network mask.
- **netmask6** (`integer`, optional): Network mask.
  - Range: min=0 max=128
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **ovs_bonds** (`string`, format: `pve-iface-list`, optional): Specify the interfaces used by the bonding device.
- **ovs_bridge** (`string`, format: `pve-iface`, optional): The OVS bridge associated with a OVS port. This is required when you create an OVS port.
- **ovs_options** (`string`, optional): OVS interface options.
- **ovs_ports** (`string`, format: `pve-iface-list`, optional): Specify the interfaces you want to add to your bridge.
- **ovs_tag** (`integer`, optional): Specify a VLan tag (used by OVSPort, OVSIntPort, OVSBond)
  - Range: min=1 max=4094
- **slaves** (`string`, format: `pve-iface-list`, optional): Specify the interfaces used by the bonding device.
- **type** (`string`, required): Network interface type
  - Values: `bridge`, `bond`, `eth`, `alias`, `vlan`, `OVSBridge`, `OVSBond`, `OVSPort`, `OVSIntPort`, `unknown`
- **vlan-id** (`integer`, optional): vlan-id for a custom named vlan interface (ifupdown2 only).
  - Range: min=1 max=4094
- **vlan-raw-device** (`string`, format: `pve-iface`, optional): Specify the raw interface for the vlan interface.

---

### DELETE `/nodes/{node}/network/{iface}`

**Delete network device configuration**

**Parameters:**

- **iface** (`string`, format: `pve-iface`, required): Network interface name.
- **node** (`string`, format: `pve-node`, required): The cluster node name.

---
