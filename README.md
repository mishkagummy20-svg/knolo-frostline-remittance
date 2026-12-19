# Frostline Remittance Evidence Pack
**Knolo challenge #294, Lane 3 — standalone entry.**

A fictional AP team must decide where a consolidated payment belongs. Explicit trace-matched remittance reserves 840.00 KGS for FL-A-17 and 360.00 KGS for FL-B-29. This closes FL-A-17 and leaves 350.00 KGS on FL-B-29. A later 500.00 KGS deposit has no remittance and stays entirely unapplied. It is not assumed to pay the older balance, and the pack does not infer a refund or overpayment credit.

Six fictional primary source records inside the pack preserve their separate roles: two invoices, one identified bank posting, one payer remittance, a second unmatched posting, and the case-specific evidence policy. The demo derives balances from the retrieved invoices and trace-matched bank/remittance pair. It refuses an answer if the remittance is missing, the bank trace or total does not agree, or the question is unsupported. This is a training case, not an accounting standard or advice.

## Verify the existing pack and replay locally

Reference run: Linux, Node 24, Python 3, official `@knolo/cli@6.2.11`, `@knolo/mcp@0.2.4`, `@knolo/box@0.1.2`. Install the official packages once, in a separate directory:

```sh
mkdir knolo-runtime && cd knolo-runtime
npm install --ignore-scripts --no-audit --no-fund --no-save @knolo/cli@6.2.11 @knolo/mcp@0.2.4 @knolo/box@0.1.2
```

From the repository checkout, use absolute local paths:

```sh
KNOLO_CLI=/path/to/knolo-runtime/node_modules/.bin/knolo \
KNOLO_MCP=/path/to/knolo-runtime/node_modules/.bin/knolo-mcp sh replay.sh
```

The replay uses a temporary home and audit directory, a pinned read-only stdio mount, and no external model or network calls. It verifies and cites all six shipped receipt bundles with official CLI commands, asks the official MCP server to search the six roles again, prints the case answers and checks five deterministic tests. The six bundled `.verify.json` and `.cite.json` outputs are genuine official CLI output; new live queries may create new receipt IDs. Useful direct commands:

```sh
knolo receipt verify receipts/remittance.json --pack skills.v5
knolo receipt cite receipts/remittance.json --pack skills.v5
python3 -m unittest -q
```

Pin: see `pin.json` (`sha256` and `stateRoot`); use the shipped bytes to verify the shipped receipts. A rebuilt image is a separate build and need not retain the original pin. Sources are the six Markdown records under `skills/`. Use the official [build/export guide](https://github.com/HiveForensics-AI/knolo-core/blob/main/docs/guides/pack-share-mount.md) with absolute paths to that directory and a new empty managed-skills directory, then export skill scope only with `--license Apache-2.0` (never `--allow-private`). The [portable receipt guide](https://github.com/HiveForensics-AI/knolo-core/blob/main/docs/guides/receipt-bundle.md) explains export, verify and cite.

## Limits, rights and AI use

Receipts prove pack/query integrity and replay, not whether a claim is true. The generated locator list refers to separate records, and no one receipt attests the entire balance calculation. The custom deterministic answer program is for this exact fictional scenario and expects the attributes retrieved directly from MCP; it does not independently authenticate arbitrary pasted query results, does not infer missing facts, and does not move money. Linux verified; Windows, macOS, other package versions, and live data not tested. This example has not been deployed or tested on real data.

Distributed under Apache-2.0 (see `LICENSE`); no real customer data, copied competitor materials or previous Payment Audit code. ChatGPT assisted in authoring the case, helper code, tests and docs. The official Knolo runtime performed build, search, export, verify and cite. [Contest rules](https://github.com/HiveForensics-AI/knolo-core/issues/294).
