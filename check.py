"""Report backup and monitoring findings for a synthetic AWS and IDC inventory."""

import argparse
import json
from pathlib import Path

HEALTHY = {"backup": "current", "monitoring": "enabled"}
ALLOWED = {
    "backup": {"current", "stale", "unknown"},
    "monitoring": {"enabled", "disabled", "unknown"},
}


def findings(inventory: object) -> list[dict[str, str]]:
    if not isinstance(inventory, list):
        raise ValueError("Inventory must be a JSON array.")
    report = []
    for resource in inventory:
        if not isinstance(resource, dict):
            raise ValueError("Each resource must be a JSON object.")
        resource_id = resource.get("id")
        environment = resource.get("environment")
        if not isinstance(resource_id, str) or not resource_id.strip() or environment not in ("aws", "idc"):
            raise ValueError("Each resource needs an ID and an aws or idc environment.")
        for check, healthy in HEALTHY.items():
            status = resource.get(check, "unknown")
            if not isinstance(status, str) or status not in ALLOWED[check]:
                raise ValueError(f"{resource_id}: unexpected {check} status.")
            if status != healthy:
                report.append({
                    "resource": resource_id,
                    "environment": environment,
                    "check": check,
                    "status": status,
                })
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.inventory.read_text(encoding="utf-8"))
        print(json.dumps(findings(data), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
