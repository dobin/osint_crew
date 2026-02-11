#!/usr/bin/env python
"""Entry-point for the OsinitCrew subdomain OSINT pipeline."""

import os
import sys

from osinit_crew.crew import OsinitCrew


def run():
    """Run the crew."""
    # Priority: CLI arg > env var > interactive prompt
    if len(sys.argv) > 1:
        domain = sys.argv[1]
    elif os.environ.get("TARGET_DOMAIN"):
        domain = os.environ["TARGET_DOMAIN"]
    else:
        domain = input("Enter target domain: ").strip()

    if not domain:
        print("Error: no domain provided.", file=sys.stderr)
        sys.exit(1)

    print(f"[*] Starting OSINT analysis for: {domain}")
    result = OsinitCrew().crew().kickoff(inputs={"domain": domain})
    print(result)


if __name__ == "__main__":
    run()