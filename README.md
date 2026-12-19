# Markdown Knowledge Wiki Staleness Auditor

## Pain solved
LLM knowledge-base compilers turn notes into Markdown wikis, but broken links and stale pages silently reduce retrieval quality.

## Why now
Self-hosted Markdown knowledge bases with MCP access are trending because teams want simple, local alternatives to embedding stacks.

## Install / run
Requires Python 3.9+. No third-party packages.

```bash
python markdown-knowledge-wiki-staleness-auditor-20260803.py --help
python markdown-knowledge-wiki-staleness-auditor-20260803.py examples/wiki --json
python markdown-knowledge-wiki-staleness-auditor-20260803.py examples/wiki --mermaid
python markdown-knowledge-wiki-staleness-auditor-20260803.py examples/wiki --require-owner --json
python self_check.py
```

Use `--mermaid` to render a local-link graph that can be pasted into GitHub
Markdown for wiki maintenance planning.
Use `--require-owner` to require `owner:` or `owners:` frontmatter on every
Markdown page and include `missing_owners` in JSON output.

Local links that escape the audited root through `..` or a symlink are treated
as broken, even when the outside file exists.

## Use the exit code in CI

Pass a directory of UTF-8 Markdown files as the first argument.

| Exit | Meaning |
| --- | --- |
| `0` | Scan completed with no broken links or required owners missing. Stale pages alone lower the score. |
| `1` | Scan completed with findings. Read the report on standard output. |
| `2` | Invalid arguments or incomplete scan. Read the diagnostic on standard error. No report is written. |

The sample wiki links to `missing.md`, so the example audits exit with `1`.
A missing directory, a file passed as the root, an unreadable directory or
a page with invalid UTF-8 stops the audit with `2`. An existing empty directory
still produces a report with `markdown_files` set to `0`.

## Roadmap
- MCP resource manifest export

## License
MIT
