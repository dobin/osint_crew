import json
import socket
import subprocess
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field



# ── WhatWeb Tool ─────────────────────────────────────────────────────────────

class WhatwebToolInput(BaseModel):
    """Input schema for WhatwebTool."""
    domain: str = Field(..., description="The domain to fingerprint with WhatWeb.")


class WhatwebTool(BaseTool):
    name: str = "WhatWeb"
    description: str = (
        "Runs whatweb against a domain to identify web technologies, CMS, "
        "server software, and other interesting details. Returns JSON output."
    )
    args_schema: Type[BaseModel] = WhatwebToolInput

    def _run(self, domain: str) -> str:
        try:
            result = subprocess.run(
                ["whatweb", domain, "--log-json=/dev/stdout", "--quiet"],
                capture_output=True,
                text=True,
                timeout=60,
            )
        except FileNotFoundError:
            return json.dumps({"error": "whatweb is not installed or not on PATH"})
        except subprocess.TimeoutExpired:
            return json.dumps({"error": "whatweb timed out after 60 seconds"})

        output = result.stdout.strip()
        if not output:
            return json.dumps({"domain": domain, "info": "no output from whatweb"})

        # whatweb --log-json outputs a JSON array or one JSON object per line
        try:
            data = json.loads(output)
            return json.dumps({"domain": domain, "whatweb": data})
        except json.JSONDecodeError:
            return json.dumps({"domain": domain, "whatweb_raw": output})
