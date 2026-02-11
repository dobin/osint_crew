import json
import socket
import subprocess
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field



class DnsCheckToolInput(BaseModel):
    """Input schema for DnsCheckTool."""
    domain: str = Field(..., description="The domain/subdomain to check for DNS resolution.")


class DnsCheckTool(BaseTool):
    name: str = "DNS Checker"
    description: str = (
        "Checks whether a domain resolves in DNS. "
        "Returns JSON with the domain and a boolean dns_exists field."
    )
    args_schema: Type[BaseModel] = DnsCheckToolInput

    def _run(self, domain: str) -> str:
        try:
            results = socket.getaddrinfo(domain, None)
            ips = list({r[4][0] for r in results})
            return json.dumps({"domain": domain, "dns_exists": True, "resolved_ips": ips})
        except socket.gaierror:
            return json.dumps({"domain": domain, "dns_exists": False, "resolved_ips": []})
        except Exception as e:
            return json.dumps({"domain": domain, "dns_exists": False, "error": str(e)})
