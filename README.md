# pve-spec-query

An MCP server that provides searchable access to the Proxmox VE REST API specification. Built for AI agents that need to understand and work with the Proxmox API — particularly for VDI automation, VM lifecycle management, and infrastructure tooling.

## Architecture

Same pattern as `horizon-spec-query`: the official Proxmox API schema (`source.js` from `pve-docs`) is parsed at startup into an indexed, searchable structure. Pre-generated hierarchical markdown docs are available for full sub-domain retrieval.

### Data Sources

- **`pve-api-schema.json`** — The canonical Proxmox VE API schema (parsed from the official `apidoc.js`), containing all 480 endpoints with full parameter schemas, return types, and permission requirements.
- **`docs/`** — Pre-generated hierarchical markdown documentation, split by domain and sub-domain for targeted retrieval.

### Tools

| Tool | Purpose |
|------|---------|
| `pve_list_api_domains` | List the 6 top-level API domains with endpoint counts |
| `pve_get_domain_overview` | Get structure/overview of a domain (e.g. `/nodes`, `/cluster`) |
| `pve_search_endpoints` | Keyword search across paths, descriptions, and parameters |
| `pve_get_endpoint_detail` | Full parameter/return schema for a specific endpoint path |
| `pve_get_subdomain_doc` | Retrieve full docs for a `/nodes/{node}` sub-domain |
| `pve_search_parameters` | Find which endpoints accept a given parameter name |

## Setup

Requires [uv](https://docs.astral.sh/uv/) and Python 3.11+. Dependencies (MCP Python SDK 2.x) are pinned in `uv.lock`.

### Run standalone

```bash
git clone https://github.com/Praxova/pve-spec-query.git
cd pve-spec-query
uv run python pve_spec_query.py
```

### MCP client config (Claude Code, Claude Desktop, Agora)

```json
{
  "mcpServers": {
    "pve-spec-query": {
      "command": "uv",
      "args": [
        "run", "--frozen", "--quiet",
        "--directory", "/path/to/pve-spec-query",
        "python", "pve_spec_query.py"
      ]
    }
  }
}
```

For a Claude Code project `.mcp.json`, a sibling checkout keeps the path portable across contributors:
`"--directory", "${CLAUDE_PROJECT_DIR:-.}/../pve-spec-query"`.

`PVE_SCHEMA_PATH` and `PVE_DOCS_PATH` override the bundled `pve-api-schema.json` and `docs/` if you need a different Proxmox VE version.

## Schema Coverage

- **480 total endpoints** across 6 domains
- `/nodes/{node}/qemu` — 91 endpoints (VM lifecycle, snapshots, cloning, migration, etc.)
- `/nodes/{node}/lxc` — 57 endpoints (container management)
- `/cluster` — 122 endpoints (HA, firewall, backup, ACME, SDN, etc.)
- `/access` — 36 endpoints (users, groups, roles, ACLs, auth domains)
- Full parameter schemas including types, formats, enums, defaults, ranges, and patterns

## Proxmox VE API Version

Based on PVE 9.x API schema. Proxmox maintains API compatibility within major versions.
