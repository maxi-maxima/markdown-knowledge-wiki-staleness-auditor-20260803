# Markdown 知识库 Wiki 过期与断链审计器

## 解决的痛点
LLM 知识库常由 Markdown 组成，断链和过期页面会悄悄降低检索质量。

## 为什么现在值得做
本地、自托管 Markdown 知识库和 MCP 访问正在升温，轻量质量检查很实用。

## 安装 / 运行
需要 Python 3.9+，无第三方依赖。

```bash
python *.py --help
python markdown-knowledge-wiki-staleness-auditor-20260803.py examples/wiki --json
python markdown-knowledge-wiki-staleness-auditor-20260803.py examples/wiki --mermaid
python markdown-knowledge-wiki-staleness-auditor-20260803.py examples/wiki --require-owner --json
python self_check.py
```

使用 `--mermaid` 可以输出可粘贴到 GitHub Markdown 的本地链接图。使用 `--require-owner` 可以要求每个 Markdown 页面包含 `owner:` 或 `owners:` frontmatter，并在 JSON 中输出 `missing_owners`。

通过 `..` 或符号链接逃出审计根目录的本地链接会按断链处理，即使外部文件真实存在。

## 示例
查看 `examples/` 中的输入文件和期望输出。

## 路线图
- MCP resource manifest 导出

## 许可证
MIT
