
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("partner-a-service-security")
BASE = Path(__file__).resolve().parent

@mcp.tool()
def service_version_evidence() -> str:
    """Read collected service version evidence."""
    return (BASE / "results/service_versions.txt").read_text()

@mcp.tool()
def ftp_configuration_evidence() -> str:
    """Read collected FTP configuration evidence."""
    return (BASE / "results/ftp_check.txt").read_text()

@mcp.tool()
def smb_configuration_evidence() -> str:
    """Read collected SMB configuration evidence."""
    return (BASE / "results/smb_check.txt").read_text()

@mcp.tool()
def security_guidance() -> str:
    """Read the local security knowledge base."""
    return (BASE / "cve_knowledge_base.md").read_text()

if __name__ == "__main__":
    mcp.run(transport="stdio")
