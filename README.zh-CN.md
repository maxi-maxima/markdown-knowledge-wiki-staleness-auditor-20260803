# Markdown 知识库 Wiki 过期与断链审计器

## 解决的痛点
LLM 知识库常由 Markdown 组成，断链和过期页面会悄悄降低检索质量。

## 为什么现在值得做
本地、自托管 Markdown 知识库和 MCP 访问正在升温，轻量质量检查很实用。

## 安装 / 运行
需要 Python 3.9+，无第三方依赖。

```bash
python markdown-knowledge-wiki-staleness-auditor-20260803.py --help
python markdown-knowledge-wiki-staleness-auditor-20260803.py examples/wiki --json
python markdown-knowledge-wiki-staleness-auditor-20260803.py examples/wiki --mermaid
python markdown-knowledge-wiki-staleness-auditor-20260803.py examples/wiki --require-owner --json
python self_check.py
```

使用 `--mermaid` 可以输出可粘贴到 GitHub Markdown 的本地链接图。使用 `--require-owner` 可以要求每个 Markdown 页面包含 `owner:` 或 `owners:` frontmatter，并在 JSON 中输出 `missing_owners`。

通过 `..` 或符号链接逃出审计根目录的本地链接会按断链处理，即使外部文件真实存在。

## 在 CI 中判断扫描结果

第一个参数应指向存放 UTF-8 Markdown 文件的目录。

| 退出码 | 含义 |
| --- | --- |
| `0` | 扫描完成，未发现断链或必填负责人缺失。仅有过期页面时只扣分。 |
| `1` | 扫描完成，发现断链或必填负责人缺失。可从标准输出读取报告。 |
| `2` | 参数有误或扫描未完成。错误原因写入标准错误流，不输出报告。 |

示例知识库中有一条指向 `missing.md` 的断链，因此示例审计命令返回 `1`。
目录不存在、误传普通文件、无法读取子目录或页面含无效 UTF-8 时，审计会停止并返回 `2`。
如果目录存在且为空，仍会生成报告，`markdown_files` 为 `0`。

## 路线图
- MCP resource manifest 导出

## 许可证
MIT
