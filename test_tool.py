import json
import unittest
from mcp_smoke_generator import load_config, generate

class McpSmokeGeneratorTests(unittest.TestCase):
    def test_generates_script(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'mcp.json'
            p.write_text(json.dumps({'mcpServers':{'demo':{'command':'python','args':['server.py'],'env':{'TOKEN':'x'}}}}))
            script, manifest=generate(load_config(p))
        self.assertIn('Checking demo', script)
        self.assertEqual(manifest[0]['env_keys'], ['TOKEN'])

if __name__ == '__main__':
    unittest.main()
