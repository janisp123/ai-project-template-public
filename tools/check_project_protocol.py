from pathlib import Path
import json
from stamp_public_build import stamp

root = Path(__file__).resolve().parents[1]
for path in ("README.md", "AGENTS.md", "docs/TD_LIST.md", "docs/WORK_CHECKPOINT.md", "docs/AGENT_PROTOCOL.md", "docs/DELIVERY_POLICY.md", "docs/NEW_PROJECT_SETUP.md", ".github/pull_request_template.md"):
    assert (root / path).is_file(), f"Missing {path}"
spec = json.loads((root / "docs/github-rulesets/public-project.json").read_text())
assert spec["enforcement"] == "active" and not spec["bypass_actors"]
rules = {rule["type"]: rule.get("parameters", {}) for rule in spec["rules"]}
assert {"deletion", "non_fast_forward", "pull_request"} <= rules.keys()
assert {"context": "protocol", "integration_id": 15368} in rules["required_status_checks"]["required_status_checks"]
site = root / "site"
if site.exists() or site.is_symlink():
    assert not site.is_symlink() and site.is_dir(), "site must be a real directory"
    for entry in site.rglob("*"):
        assert not entry.is_symlink(), f"Symbolic link in public site: {entry.relative_to(root)}"
        assert not entry.name.startswith("."), f"Hidden file or directory in public site: {entry.relative_to(root)}"
    index = site / "index.html"
    assert index.is_file(), "Public site requires site/index.html"
    stamp(index.read_bytes(), "0" * 40, 1796376840)
print("PASS: Public project starter baseline")
