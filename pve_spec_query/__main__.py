"""Allow ``python -m pve_spec_query``."""

from pve_spec_query import mcp

mcp.run(transport="stdio")
