#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
: "${KNOLO_CLI:?set KNOLO_CLI to official knolo binary}"
: "${KNOLO_MCP:?set KNOLO_MCP to official knolo-mcp binary}"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
export HOME="$tmp"
python3 - "$root" "$tmp" <<'PY'
import json,sys
from pathlib import Path
root,tmp=map(Path,sys.argv[1:])
pin=json.loads((root/'pin.json').read_text())
mount=dict(id='skills',path=str(root/'skills.v5'),sha256=pin['sha256'],stateRoot=pin['stateRoot'],
           policyPath=str(root/'policy.json'),agents=['reader'],principal='box:reader')
(tmp/'mcp.json').write_text(json.dumps(dict(agentId='reader',grokHome=str(tmp),auditDir=str(tmp/'audit'),mounts=[mount])))
PY
for role in invoice_a invoice_b remittance matched_posting unallocated_posting policy; do
 "$KNOLO_CLI" receipt verify "$root/receipts/$role.json" --pack "$root/skills.v5"
 "$KNOLO_CLI" receipt cite "$root/receipts/$role.json" --pack "$root/skills.v5"
done
timeout 25s python3 "$root/smoke.py" "$KNOLO_MCP" "$tmp/mcp.json" "$tmp/search.json"
for question in balance unapplied refund; do
 python3 "$root/answer.py" "$question" "$tmp/search.json"
done
(cd "$root" && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -q)
