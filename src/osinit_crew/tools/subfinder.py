import json
import socket
import subprocess
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class SubfinderToolInput(BaseModel):
    """Input schema for SubfinderTool."""
    domain: str = Field(..., description="The target domain to enumerate subdomains for (e.g. example.com).")


class SubfinderTool(BaseTool):
    name: str = "Subfinder"
    description: str = (
        "Runs subfinder to enumerate subdomains for a given domain. "
        "Returns a JSON list of discovered subdomains."
    )
    args_schema: Type[BaseModel] = SubfinderToolInput

    def _run(self, domain: str) -> str:
        try:
            result = subprocess.run(
                ["/home/dobin/go/bin/subfinder", "-d", domain, "-silent", "-json"],
                capture_output=True,
                text=True,
                timeout=120,
            )
        except FileNotFoundError:
            return json.dumps({"error": "subfinder is not installed or not on PATH"})
        except subprocess.TimeoutExpired:
            return json.dumps({"error": "subfinder timed out after 120 seconds"})

        subdomains = []
        for line in result.stdout.strip().splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
                host = data.get("host", "")
                if host:
                    subdomains.append(host)
            except json.JSONDecodeError:
                # Some versions output plain hostnames
                subdomains.append(line)

        # Deduplicate while preserving order
        seen = set()
        unique = []
        for s in subdomains:
            if s not in seen:
                seen.add(s)
                unique.append(s)

        return json.dumps({"domain": domain, "subdomains": unique, "count": len(unique)})
