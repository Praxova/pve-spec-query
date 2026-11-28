# /nodes/{node}/vncwebsocket

### GET `/nodes/{node}/vncwebsocket`

**Opens a weksocket for VNC traffic.**

**Permissions:** Restricted to users on realm 'pam'. You also need to pass a valid ticket (vncticket).

**Parameters:**

- **node** (`string`, format: `pve-node`, required): The cluster node name.
- **port** (`integer`, required): Port number returned by previous vncproxy call.
  - Range: min=5900 max=5999
- **vncticket** (`string`, required): Ticket from previous call to vncproxy.

**Returns:** `object`

- **port** (`string`, required): No description

---
