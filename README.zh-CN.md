# MCP Server 冒烟测试脚本生成器

## 解决的痛点
MCP 配置添加很容易，但在电脑和 CI 中稳定验证很难；团队需要让 Agent 依赖工具前先跑的冒烟清单。

## 为什么现在值得做
MCP 已成为 Agent 工具集成默认层，复杂度、兼容性和可重复测试正是社区热点。

## 安装 / 运行
需要 Python 3.9+，运行时不依赖第三方包。

```bash
python mcp_smoke_generator.py --help
```

## 示例
输入：
```text
{"mcpServers":{"filesystem":{"command":"npx","args":["-y","@modelcontextprotocol/server-filesystem","."]}}}
```

命令：
```bash
python mcp_smoke_generator.py examples/mcp.json --out smoke.sh --manifest manifest.json
```

示例输出：
```json
Wrote smoke.sh and manifest.json for 1 servers
```

## 自检
```bash
python -m unittest discover -v
```

## 路线图
- 增加更多生态规则。
- 输出 GitHub Actions 注释。
- 支持 SARIF/JSON Lines 以便 CI 使用。

## License
MIT
