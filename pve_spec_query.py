#!/usr/bin/env python3
"""
pve-spec-query MCP Server

An MCP server that provides searchable access to the Proxmox VE REST API
specification. Designed for AI agents building on the Proxmox API — particularly
for VDI automation, VM lifecycle management, and infrastructure tooling.

Follows the same pattern as horizon-spec-query.
"""

import json
import os
import re
from pathlib import Path
from typing import Optional

from importlib.metadata import PackageNotFoundError, version as _pkg_version

from mcp.server.mcpserver import MCPServer

try:
    __version__ = _pkg_version("pve-spec-query")
except PackageNotFoundError:  # running from a bare checkout
    __version__ = "0.0.0+local"
from pydantic import BaseModel, Field

# ---------------------------------------------------------------------------
# Load and index the API schema at startup
# ---------------------------------------------------------------------------

SCHEMA_PATH = os.environ.get(
    "PVE_SCHEMA_PATH",
    os.path.join(os.path.dirname(__file__), "pve-api-schema.json"),
)
DOCS_PATH = os.environ.get(
    "PVE_DOCS_PATH",
    os.path.join(os.path.dirname(__file__), "docs"),
)


def _load_schema() -> list:
    with open(SCHEMA_PATH, "r") as f:
        return json.load(f)


def _flatten_endpoints(node: dict, endpoints: list | None = None) -> list[dict]:
    """Recursively flatten the nested API schema into a list of endpoint records."""
    if endpoints is None:
        endpoints = []

    path = node.get("path", "")
    info = node.get("info", {})

    for method in ("GET", "POST", "PUT", "DELETE"):
        if method in info:
            ep = {
                "method": method,
                "path": path,
                "description": info[method].get("description", ""),
                "parameters": info[method].get("parameters", {}).get("properties", {}),
                "returns": info[method].get("returns", {}),
                "permissions": info[method].get("permissions", {}),
                "protected": info[method].get("protected", 0),
            }
            endpoints.append(ep)

    for child in node.get("children", []):
        _flatten_endpoints(child, endpoints)

    return endpoints


# Build indexes
_schema = _load_schema()
_all_endpoints: list[dict] = []
for domain in _schema:
    _flatten_endpoints(domain, _all_endpoints)

# Build a path-to-endpoints lookup
_path_index: dict[str, list[dict]] = {}
for ep in _all_endpoints:
    _path_index.setdefault(ep["path"], []).append(ep)

# Build domain list
_domains = [d.get("path", "") for d in _schema]

import sys
print(f"[pve-spec-query] Loaded {len(_all_endpoints)} endpoints across {len(_domains)} domains", file=sys.stderr)

# ---------------------------------------------------------------------------
# MCP Server
# ---------------------------------------------------------------------------

mcp = MCPServer("pve_spec_query", version=__version__)


# --- Tool input models ---


class ListDomainsInput(BaseModel):
    """No parameters needed."""
    model_config = {"extra": "forbid"}


class GetDomainOverviewInput(BaseModel):
    domain: str = Field(
        description=(
            "Top-level API domain path. One of: /cluster, /nodes, /storage, "
            "/access, /pools, /version"
        )
    )
    model_config = {"extra": "forbid"}


class SearchEndpointsInput(BaseModel):
    query: str = Field(
        description=(
            "Search term to match against endpoint paths, descriptions, and "
            "parameter names. Examples: 'clone', 'firewall', 'snapshot', "
            "'qemu', 'migrate', 'storage', 'ceph', 'network', 'lxc'"
        )
    )
    method: Optional[str] = Field(
        default=None,
        description="Filter by HTTP method: GET, POST, PUT, DELETE",
    )
    max_results: int = Field(
        default=20,
        description="Maximum number of results to return (1-50)",
        ge=1,
        le=50,
    )
    model_config = {"extra": "forbid"}


class GetEndpointDetailInput(BaseModel):
    path: str = Field(
        description=(
            "Full API path to look up, e.g. '/nodes/{node}/qemu/{vmid}/clone' "
            "or '/access/ticket'"
        )
    )
    method: Optional[str] = Field(
        default=None,
        description="Specific HTTP method to show. If omitted, shows all methods for the path.",
    )
    model_config = {"extra": "forbid"}


class GetSubdomainDocInput(BaseModel):
    subdomain: str = Field(
        description=(
            "Name of a /nodes/{node} sub-domain to retrieve full docs for. "
            "Examples: 'qemu', 'lxc', 'storage', 'network', 'firewall', "
            "'ceph', 'disks', 'tasks', 'vzdump'"
        )
    )
    model_config = {"extra": "forbid"}


class SearchSchemaInput(BaseModel):
    query: str = Field(
        description=(
            "Search for specific parameter names, types, or formats across "
            "the entire API. Useful for finding which endpoints accept a "
            "given parameter. Examples: 'vmid', 'storage', 'bridge', "
            "'pool', 'content', 'digest'"
        )
    )
    max_results: int = Field(
        default=15,
        description="Maximum number of results (1-50)",
        ge=1,
        le=50,
    )
    model_config = {"extra": "forbid"}


# --- Tools ---


@mcp.tool(name="pve_list_api_domains")
async def list_api_domains(params: ListDomainsInput) -> str:
    """List all top-level API path prefixes in the Proxmox VE spec.

    Returns the six API domains (/cluster, /nodes, /storage, /access,
    /pools, /version) with endpoint counts. Start here to understand
    the API surface."""
    lines = ["# Proxmox VE API Domains", ""]
    for domain in _schema:
        path = domain.get("path", "")
        text = domain.get("text", "")

        def _count(n):
            c = len(n.get("info", {}))
            for ch in n.get("children", []):
                c += _count(ch)
            return c

        count = _count(domain)
        lines.append(f"- **{path}** ({text}): {count} endpoints")

    lines.append(f"\nTotal: {len(_all_endpoints)} endpoints")
    lines.append("\nUse `pve_get_domain_overview` for details on a specific domain.")
    lines.append("Use `pve_search_endpoints` to find endpoints by keyword.")
    return "\n".join(lines)


@mcp.tool(name="pve_get_domain_overview")
async def get_domain_overview(params: GetDomainOverviewInput) -> str:
    """Get an overview of a top-level API domain showing its sub-paths and
    endpoint counts. For /nodes, shows the 40 sub-domains under /nodes/{node}."""
    domain_data = None
    for d in _schema:
        if d.get("path") == params.domain:
            domain_data = d
            break

    if not domain_data:
        return f"Domain '{params.domain}' not found. Valid: {', '.join(_domains)}"

    def _count(n):
        c = len(n.get("info", {}))
        for ch in n.get("children", []):
            c += _count(ch)
        return c

    lines = [f"# {params.domain} API Overview", ""]

    if params.domain == "/nodes":
        node_param = domain_data["children"][0]  # /nodes/{node}
        lines.append("## Sub-domains under /nodes/{node}")
        lines.append("")
        for child in node_param.get("children", []):
            cpath = child.get("path", "")
            ccount = _count(child)
            desc = ""
            if "info" in child:
                for m in ("GET", "POST"):
                    if m in child["info"]:
                        desc = child["info"][m].get("description", "")
                        break
            lines.append(f"- **{cpath}**: {ccount} endpoints" + (f" — {desc}" if desc else ""))
        lines.append("")
        lines.append("Use `pve_get_subdomain_doc` with the sub-domain name (e.g. 'qemu') for full docs.")
    else:
        # Show direct structure
        def _show(n, indent=0):
            path = n.get("path", "")
            count = _count(n)
            methods = list(n.get("info", {}).keys())
            desc = ""
            for m in ("GET", "POST", "PUT", "DELETE"):
                if m in n.get("info", {}):
                    desc = n["info"][m].get("description", "")
                    break
            prefix = "  " * indent
            method_str = f" [{', '.join(methods)}]" if methods else ""
            lines.append(f"{prefix}- **{path}**{method_str}: {desc}")
            for ch in n.get("children", []):
                _show(ch, indent + 1)

        _show(domain_data)

    return "\n".join(lines)


@mcp.tool(name="pve_search_endpoints")
async def search_endpoints(params: SearchEndpointsInput) -> str:
    """Search Proxmox VE API endpoints by keyword. Matches against paths,
    descriptions, and parameter names. Use for discovery — e.g. find all
    endpoints related to 'snapshot', 'clone', 'migrate', etc."""
    query = params.query.lower()
    results = []

    for ep in _all_endpoints:
        if params.method and ep["method"] != params.method.upper():
            continue

        # Score matches
        score = 0
        path_lower = ep["path"].lower()
        desc_lower = ep["description"].lower()
        param_names = " ".join(ep["parameters"].keys()).lower()

        if query in path_lower:
            score += 3
        if query in desc_lower:
            score += 2
        if query in param_names:
            score += 1

        if score > 0:
            results.append((score, ep))

    results.sort(key=lambda x: (-x[0], x[1]["path"]))
    results = results[: params.max_results]

    if not results:
        return f"No endpoints found matching '{params.query}'."

    lines = [f"# Search results for '{params.query}' ({len(results)} matches)", ""]
    for score, ep in results:
        params_list = list(ep["parameters"].keys())
        param_str = f" — params: {', '.join(params_list[:6])}" if params_list else ""
        prot = " 🔒" if ep["protected"] else ""
        lines.append(f"- **{ep['method']}** `{ep['path']}`{prot}: {ep['description']}{param_str}")

    lines.append("")
    lines.append("Use `pve_get_endpoint_detail` for full parameter/return info on a specific path.")
    return "\n".join(lines)


@mcp.tool(name="pve_get_endpoint_detail")
async def get_endpoint_detail(params: GetEndpointDetailInput) -> str:
    """Get full detail for a specific Proxmox VE API endpoint including all
    parameters with types, descriptions, defaults, enums, and return schema.
    Provide the exact path like '/nodes/{node}/qemu/{vmid}/config'."""
    eps = _path_index.get(params.path, [])

    if not eps:
        # Try fuzzy match
        candidates = [p for p in _path_index if params.path.lower() in p.lower()]
        if candidates:
            return (
                f"Exact path '{params.path}' not found. Did you mean one of:\n"
                + "\n".join(f"  - {c}" for c in candidates[:10])
            )
        return f"Path '{params.path}' not found. Use pve_search_endpoints to discover paths."

    if params.method:
        eps = [e for e in eps if e["method"] == params.method.upper()]
        if not eps:
            return f"Method {params.method} not available at {params.path}."

    lines = [f"# {params.path}", ""]

    for ep in eps:
        lines.append(f"## {ep['method']} `{ep['path']}`")
        lines.append("")
        lines.append(f"**{ep['description']}**")
        if ep["protected"]:
            lines.append("**Protected:** Yes (requires elevated privileges)")

        perms = ep.get("permissions", {})
        if perms.get("description"):
            lines.append(f"**Permissions:** {perms['description']}")
        lines.append("")

        # Parameters
        if ep["parameters"]:
            lines.append("### Parameters")
            lines.append("")
            for pname, pprops in sorted(ep["parameters"].items()):
                ptype = pprops.get("type", "unknown")
                desc = pprops.get("description", "No description")
                optional = pprops.get("optional", 0)
                default = pprops.get("default", None)
                enum_vals = pprops.get("enum", None)
                fmt = pprops.get("format", None)
                pattern = pprops.get("pattern", None)
                minimum = pprops.get("minimum", None)
                maximum = pprops.get("maximum", None)

                req_str = "optional" if optional else "**required**"
                type_str = f"`{ptype}`"
                if fmt:
                    type_str += f" (format: `{fmt}`)"

                lines.append(f"- **{pname}** ({type_str}, {req_str}): {desc}")

                details = []
                if default is not None:
                    details.append(f"Default: `{default}`")
                if enum_vals:
                    details.append(f"Values: {', '.join(f'`{v}`' for v in enum_vals)}")
                if pattern:
                    details.append(f"Pattern: `{pattern}`")
                if minimum is not None:
                    details.append(f"Min: {minimum}")
                if maximum is not None:
                    details.append(f"Max: {maximum}")
                if details:
                    lines.append(f"  - {'; '.join(details)}")

            lines.append("")

        # Returns
        returns = ep.get("returns", {})
        if returns and returns.get("type") != "null":
            lines.append("### Returns")
            lines.append("")
            ret_type = returns.get("type", "object")
            lines.append(f"Type: `{ret_type}`")

            # Show return properties if available
            ret_props = returns.get("properties", {})
            if ret_props:
                lines.append("")
                for rname, rprops in sorted(ret_props.items()):
                    rtype = rprops.get("type", "unknown")
                    rdesc = rprops.get("description", "")
                    lines.append(f"- **{rname}** (`{rtype}`): {rdesc}")

            # Show items if array
            items = returns.get("items", {})
            if items and items.get("properties"):
                lines.append("")
                lines.append("Array item properties:")
                for iname, iprops in sorted(items["properties"].items()):
                    itype = iprops.get("type", "unknown")
                    idesc = iprops.get("description", "")
                    lines.append(f"- **{iname}** (`{itype}`): {idesc}")

            # Links
            links = returns.get("links", [])
            if links:
                lines.append("")
                lines.append("Related links:")
                for link in links:
                    lines.append(f"- {link.get('rel', '')}: `{link.get('href', '')}`")

            lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


@mcp.tool(name="pve_get_subdomain_doc")
async def get_subdomain_doc(params: GetSubdomainDocInput) -> str:
    """Get the full generated documentation for a /nodes/{node} sub-domain.

    Available sub-domains: qemu, lxc, ceph, storage, network, firewall,
    disks, tasks, vzdump, services, certificates, apt, scan, hardware,
    replication, sdn, config, dns, time, and more.

    WARNING: 'qemu' and 'lxc' are very large (200KB+ and 80KB+). Consider
    using pve_search_endpoints or pve_get_endpoint_detail for targeted
    lookups instead."""
    doc_path = Path(DOCS_PATH) / "nodes" / f"{params.subdomain}.md"

    if not doc_path.exists():
        # List available sub-domains
        available = sorted(
            p.stem for p in Path(DOCS_PATH, "nodes").glob("*.md") if p.stem != "index"
        )
        return (
            f"Sub-domain '{params.subdomain}' not found.\n"
            f"Available: {', '.join(available)}"
        )

    content = doc_path.read_text()

    # Warn if large
    size_kb = len(content) / 1024
    header = ""
    if size_kb > 50:
        header = (
            f"⚠️ This document is {size_kb:.0f}KB. Consider using "
            f"pve_search_endpoints or pve_get_endpoint_detail for "
            f"targeted lookups.\n\n"
        )

    return header + content


@mcp.tool(name="pve_search_parameters")
async def search_parameters(params: SearchSchemaInput) -> str:
    """Search for specific parameter names across the entire Proxmox VE API.

    Useful for finding which endpoints accept a given parameter (e.g. 'vmid',
    'storage', 'pool', 'bridge', 'memory', 'cores', 'ostype')."""
    query = params.query.lower()
    results = []

    for ep in _all_endpoints:
        for pname, pprops in ep["parameters"].items():
            pname_lower = pname.lower()
            pdesc_lower = pprops.get("description", "").lower()
            ptype = pprops.get("type", "")
            pfmt = pprops.get("format", "")

            if (
                query in pname_lower
                or query in pdesc_lower
                or query in ptype
                or query in pfmt
            ):
                results.append(
                    {
                        "endpoint": f"{ep['method']} {ep['path']}",
                        "param": pname,
                        "type": pprops.get("type", "unknown"),
                        "format": pprops.get("format", ""),
                        "description": pprops.get("description", ""),
                        "optional": pprops.get("optional", 0),
                    }
                )

    results = results[: params.max_results]

    if not results:
        return f"No parameters matching '{params.query}' found."

    lines = [f"# Parameters matching '{params.query}' ({len(results)} results)", ""]
    for r in results:
        opt = "optional" if r["optional"] else "required"
        fmt = f", format: {r['format']}" if r["format"] else ""
        lines.append(
            f"- **{r['param']}** (`{r['type']}`{fmt}, {opt}) on "
            f"`{r['endpoint']}`: {r['description'][:120]}"
        )

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    mcp.run(transport="stdio")
