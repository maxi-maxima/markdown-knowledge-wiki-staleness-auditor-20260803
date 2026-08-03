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
python self_check.py
```

## 示例
查看 `examples/` 中的输入文件和期望输出。

## 路线图
- Frontmatter 负责人检查
- Mermaid 图输出
- MCP resource manifest 导出

## 许可证
MIT
