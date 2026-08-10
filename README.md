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
python self_check.py
```

Use `--mermaid` to render a local-link graph that can be pasted into GitHub
Markdown for wiki maintenance planning.

## Example
See `examples/` for input files and expected output.

## Roadmap
- Frontmatter owner checks
- MCP resource manifest export

## License
MIT
