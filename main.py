import os

os.environ.setdefault("FASTMCP_TRANSPORT", "http")
os.environ.setdefault("FASTMCP_HOST", "0.0.0.0")
os.environ.setdefault("FASTMCP_PORT", os.environ.get("PORT", "8000"))

from nanobanana_mcp_server.server import main

main()
