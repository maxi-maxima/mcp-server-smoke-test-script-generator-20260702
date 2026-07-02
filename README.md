# MCP Server Smoke Test Script Generator

## Pain point
MCP server configs are easy to add but hard to verify consistently across laptops and CI; teams need a generated smoke-test checklist before agents rely on tools.

## Why now
MCP is now a default integration layer for agents, and community discussions focus on complexity, compatibility, and repeatable testing.

## Install / run
Requires Python 3.9+ and no runtime third-party packages.

```bash
python mcp_smoke_generator.py --help
```

## Example
Input:
```text
{"mcpServers":{"filesystem":{"command":"npx","args":["-y","@modelcontextprotocol/server-filesystem","."]}}}
```

Command:
```bash
python mcp_smoke_generator.py examples/mcp.json --out smoke.sh --manifest manifest.json
```

Example output:
```json
Wrote smoke.sh and manifest.json for 1 servers
```

## Self-check
```bash
python -m unittest discover -v
```

## Roadmap
- Add more ecosystem-specific rules.
- Emit GitHub Actions annotations.
- Support SARIF/JSON Lines output for CI ingestion.

## License
MIT
