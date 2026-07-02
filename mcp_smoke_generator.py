#!/usr/bin/env python
import argparse, json, shlex
from pathlib import Path

def load_config(path):
    raw=json.loads(Path(path).read_text(encoding='utf-8'))
    return raw.get('mcpServers', raw.get('servers', raw))
def command_for(name, cfg):
    if isinstance(cfg, str): return cfg
    if 'command' in cfg:
        args=' '.join(shlex.quote(str(a)) for a in cfg.get('args', []))
        return (cfg['command']+' '+args).strip()
    if 'url' in cfg: return 'curl -fsS '+shlex.quote(cfg['url'])
    return '# Unknown launch shape for '+name
def generate(config):
    lines=['#!/usr/bin/env bash','set -euo pipefail','echo "MCP smoke test started"']
    manifest=[]
    for name,cfg in sorted(config.items()):
        cmd=command_for(name,cfg)
        timeout=int(cfg.get('timeout',5)) if isinstance(cfg,dict) else 5
        lines += [f'echo "Checking {name}"', f'timeout {timeout}s {cmd} --help >/tmp/mcp-{name}.help 2>&1 || true', f'test -s /tmp/mcp-{name}.help && echo "{name}: produced help output" || echo "{name}: no help output; inspect manually"']
        manifest.append({'name':name,'launch':cmd,'timeout_seconds':timeout,'env_keys':sorted((cfg.get('env') or {}).keys()) if isinstance(cfg,dict) else []})
    lines.append('echo "MCP smoke test completed"')
    return '\n'.join(lines)+'\n', manifest
def main(argv=None):
    p=argparse.ArgumentParser(description='Generate bash smoke tests from an MCP config JSON file.')
    p.add_argument('config'); p.add_argument('--out', default='mcp-smoke-test.sh'); p.add_argument('--manifest', default='mcp-smoke-manifest.json')
    a=p.parse_args(argv); script, manifest=generate(load_config(a.config))
    Path(a.out).write_text(script, encoding='utf-8'); Path(a.manifest).write_text(json.dumps(manifest,indent=2), encoding='utf-8')
    print(f'Wrote {a.out} and {a.manifest} for {len(manifest)} servers')
if __name__=='__main__': main()
