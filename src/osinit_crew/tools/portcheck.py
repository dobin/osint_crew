import json
import socket
import subprocess
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class PortCheckToolInput(BaseModel):
    """Input schema for PortCheckTool."""
    domain: str = Field(..., description="The domain/subdomain to check for an open port 80.")


class PortCheckTool(BaseTool):
    name: str = "Port 80 Checker"
    description: str = (
        "Checks whether TCP port 80 is open on a given domain. "
        "Returns JSON with the domain and a boolean webserver_reachable field."
    )
    args_schema: Type[BaseModel] = PortCheckToolInput

    def _run(self, domain: str) -> str:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            result = sock.connect_ex((domain, 80))
            sock.close()
            reachable = result == 0
            return json.dumps({"domain": domain, "webserver_reachable": reachable})
        except Exception as e:
            return json.dumps({"domain": domain, "webserver_reachable": False, "error": str(e)})
