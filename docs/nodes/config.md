# /nodes/{node}/config

### GET `/nodes/{node}/config`

**Get node configuration options.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **property** (`string`, optional): Return only a specific property from the node configuration.
  - Default: `all`; Values: `acme`, `acmedomain0`, `acmedomain1`, `acmedomain2`, `acmedomain3`, `acmedomain4`, `acmedomain5`, `description`, `startall-onboot-delay`, `wakeonlan`

**Returns:** `object`

---

### PUT `/nodes/{node}/config`

**Set node configuration options.**

**Parameters:**

- **acme** (`string`, format: `{'account': {'default': 'default', 'description': 'ACME account config file name.', 'format': 'pve-configid', 'format_description': 'name', 'optional': 1, 'type': 'string'}, 'domains': {'description': "List of domains for this node's ACME certificate", 'format': 'pve-acme-domain-list', 'format_description': 'domain[;domain;...]', 'optional': 1, 'type': 'string'}}`, optional): Node specific ACME settings.
- **acmedomain[n]** (`string`, format: `{'alias': {'description': 'Alias for the Domain to verify ACME Challenge over DNS', 'format': 'pve-acme-alias', 'format_description': 'domain', 'optional': 1, 'type': 'string'}, 'domain': {'default_key': 1, 'description': "domain for this node's ACME certificate", 'format': 'pve-acme-domain', 'format_description': 'domain', 'type': 'string'}, 'plugin': {'default': 'standalone', 'description': 'The ACME plugin ID', 'format': 'pve-configid', 'format_description': 'name of the plugin configuration', 'optional': 1, 'type': 'string'}}`, optional): ACME domain and validation plugin
- **delete** (`string`, format: `pve-configid-list`, optional): A list of settings you want to delete.
- **description** (`string`, optional): Node description/comment.
- **digest** (`string`, optional): Prevent changes if current configuration file has different SHA1 digest. This can be used to prevent concurrent modifications.
- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **startall-onboot-delay** (`integer`, optional): Initial delay in seconds, before starting all the Virtual Guests with on-boot enabled.
  - Default: `0`; Range: min=0 max=300
- **wakeonlan** (`string`, format: `mac-addr`, optional): MAC address for wake on LAN

---
