import json
from mcp_smoke_generator import load_config, generate

def test_generates_script(tmp_path):
    p=tmp_path/'mcp.json'; p.write_text(json.dumps({'mcpServers':{'demo':{'command':'python','args':['server.py'],'env':{'TOKEN':'x'}}}}))
    script, manifest=generate(load_config(p))
    assert 'Checking demo' in script
    assert manifest[0]['env_keys']==['TOKEN']
