"""Validate the hub's catalog and its README references, entirely offline."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def check(data, readme):
    if data.get("schema_version") != 1 or not isinstance(data.get("tools"), list):
        raise ValueError("Expected a version 1 tools list")
    seen = set()
    for tool in data["tools"]:
        for field in ("id", "name", "description", "runtime", "offline_check"):
            if not isinstance(tool.get(field), str) or not tool[field].strip():
                raise ValueError(f"Missing text field {field}")
        ident = tool["id"]
        if ident in seen or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ident):
            raise ValueError(f"Duplicate or invalid tool id: {ident}")
        seen.add(ident)
        for field in ("repository", "agent_guide", "tested_kit", "current_kit"):
            url = urlsplit(tool.get(field, ""))
            if url.scheme != "https" or not url.netloc:
                raise ValueError(f"{ident}: {field} must be an HTTPS URL")
        revision = tool.get("tested_revision", "")
        if not re.fullmatch(r"[0-9a-f]{40}", revision) or revision not in urlsplit(tool["tested_kit"]).path.split("/"):
            raise ValueError(f"{ident}: pin tested_kit to the full tested commit")
        for field in ("required_packages", "optional_packages", "project_extensions", "core_imports", "core_exports"):
            items = tool.get(field)
            if not isinstance(items, list) or not all(isinstance(x, str) and x.strip() for x in items):
                raise ValueError(f"{ident}: expected a string list for {field}")
        if not tool["project_extensions"] or not tool["core_exports"]:
            raise ValueError(f"{ident}: list the project and export formats")
        if f']({tool["repository"]})' not in readme:
            raise ValueError(f"{ident}: link to the tool from the README")
    return len(seen)


if __name__ == "__main__":
    count = check(json.loads((ROOT / "catalog.json").read_text()), (ROOT / "README.md").read_text())
    print(f"Validated {count} catalog entries.")
