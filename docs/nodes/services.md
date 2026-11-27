# /nodes/{node}/services

### GET `/nodes/{node}/services`

**Service list.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.

**Returns:** `array`

---

### GET `/nodes/{node}/services/{service}`

**Directory index**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, required): Service ID
  - Values: `pveproxy`, `pvedaemon`, `spiceproxy`, `pvestatd`, `pve-cluster`, `corosync`, `pve-firewall`, `pvefw-logger`, `pve-ha-crm`, `pve-ha-lrm`, `sshd`, `syslog`, `cron`, `postfix`, `ksmtuned`, `systemd-timesyncd`

**Returns:** `array`

---

### GET `/nodes/{node}/services/{service}/state`

**Read service properties**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, required): Service ID
  - Values: `pveproxy`, `pvedaemon`, `spiceproxy`, `pvestatd`, `pve-cluster`, `corosync`, `pve-firewall`, `pvefw-logger`, `pve-ha-crm`, `pve-ha-lrm`, `sshd`, `syslog`, `cron`, `postfix`, `ksmtuned`, `systemd-timesyncd`

**Returns:** `object`

---

### POST `/nodes/{node}/services/{service}/start`

**Start service.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, required): Service ID
  - Values: `pveproxy`, `pvedaemon`, `spiceproxy`, `pvestatd`, `pve-cluster`, `corosync`, `pve-firewall`, `pvefw-logger`, `pve-ha-crm`, `pve-ha-lrm`, `sshd`, `syslog`, `cron`, `postfix`, `ksmtuned`, `systemd-timesyncd`

**Returns:** `string`

---

### POST `/nodes/{node}/services/{service}/stop`

**Stop service.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, required): Service ID
  - Values: `pveproxy`, `pvedaemon`, `spiceproxy`, `pvestatd`, `pve-cluster`, `corosync`, `pve-firewall`, `pvefw-logger`, `pve-ha-crm`, `pve-ha-lrm`, `sshd`, `syslog`, `cron`, `postfix`, `ksmtuned`, `systemd-timesyncd`

**Returns:** `string`

---

### POST `/nodes/{node}/services/{service}/restart`

**Hard restart service. Use reload if you want to reduce interruptions.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, required): Service ID
  - Values: `pveproxy`, `pvedaemon`, `spiceproxy`, `pvestatd`, `pve-cluster`, `corosync`, `pve-firewall`, `pvefw-logger`, `pve-ha-crm`, `pve-ha-lrm`, `sshd`, `syslog`, `cron`, `postfix`, `ksmtuned`, `systemd-timesyncd`

**Returns:** `string`

---

### POST `/nodes/{node}/services/{service}/reload`

**Reload service. Falls back to restart if service cannot be reloaded.**

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **service** (`string`, required): Service ID
  - Values: `pveproxy`, `pvedaemon`, `spiceproxy`, `pvestatd`, `pve-cluster`, `corosync`, `pve-firewall`, `pvefw-logger`, `pve-ha-crm`, `pve-ha-lrm`, `sshd`, `syslog`, `cron`, `postfix`, `ksmtuned`, `systemd-timesyncd`

**Returns:** `string`

---
