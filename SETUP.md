# pve-spec-query — Quick Setup

## 1. Install

Requires [uv](https://docs.astral.sh/uv/). To run the server there is nothing to clone or install first:

```bash
uvx --from git+https://github.com/Praxova/pve-spec-query pve-spec-query
```

## 2. Test a checkout

To work on the server itself. uv builds the environment from `uv.lock` on first run.

```bash
git clone https://github.com/Praxova/pve-spec-query.git
cd pve-spec-query
uv run --frozen pve-spec-query
```

## 3. Register with an MCP client

See the config blocks in [README.md](README.md#mcp-client-config-claude-code-claude-desktop-agora).

## 4. Register with Agora (if using agent registry)

```bash
# Similar to how horizon-spec-query was registered
```

## File structure

```
pve-spec-query/
├── pve_spec_query/              # Installable package
│   ├── __init__.py              # MCP server (480 endpoints indexed)
│   ├── __main__.py              # `python -m pve_spec_query`
│   ├── pve-api-schema.json      # Canonical API schema (1.9MB)
│   └── docs/                    # Hierarchical markdown docs (511KB)
│       ├── index.md             # Top-level index
│       ├── access/index.md      # /access domain (36 endpoints)
│       ├── cluster/index.md     # /cluster domain (122 endpoints)
│       ├── nodes/               # /nodes domain (311 endpoints)
│       │   ├── index.md
│       │   ├── qemu.md          # VM management (91 endpoints)
│       │   ├── lxc.md           # Container management (57 endpoints)
│       │   ├── ceph.md          # Ceph storage
│       │   ├── storage.md       # Storage management
│       │   ├── network.md       # Network config
│       │   ├── firewall.md      # Firewall rules
│       │   └── ... (33 more)
│       ├── pools/index.md
│       ├── storage/index.md
│       └── version/index.md
├── pyproject.toml               # Package definition
├── uv.lock                      # Pinned dependencies
├── README.md                    # Full documentation
└── SETUP.md                     # This file
```

## Tools provided

| Tool | Description |
|------|-------------|
| `pve_list_api_domains` | List 6 top-level domains with counts |
| `pve_get_domain_overview` | Drill into a domain's structure |
| `pve_search_endpoints` | Keyword search across all 480 endpoints |
| `pve_get_endpoint_detail` | Full schema for a specific path+method |
| `pve_get_subdomain_doc` | Full markdown doc for a node sub-domain |
| `pve_search_parameters` | Find endpoints by parameter name |
