import json
import subprocess
import sys
import tempfile
from pathlib import Path


def run_audit(root, *options):
    return subprocess.run(
        [sys.executable, 'markdown-knowledge-wiki-staleness-auditor-20260803.py', str(root), '--stale-days', '36500', *options],
        capture_output=True, text=True,
    )


def assert_input_error(root, expected, *options):
    result = run_audit(root, *options)
    assert result.returncode == 2, result
    assert not result.stdout
    assert expected in result.stderr and 'Traceback' not in result.stderr, result.stderr


r = run_audit('examples/wiki', '--json')
assert r.returncode == 1
data = json.loads(r.stdout)
assert len(data['broken_local_links']) == 1
r = run_audit('examples/wiki', '--mermaid')
assert r.returncode == 1
assert 'graph TD' in r.stdout and 'missing.md' in r.stdout
r = run_audit('examples/wiki', '--require-owner', '--json')
assert r.returncode == 1
data = json.loads(r.stdout)
assert data['missing_owners'][0]['file'].endswith('index.md')
assert data['score'] == 85
with tempfile.TemporaryDirectory() as d:
    base = Path(d)
    wiki = base / 'wiki'
    assert_input_error(base / 'missing-folder', 'missing-folder', '--json')
    wiki.mkdir()
    r = run_audit(wiki, '--json')
    assert r.returncode == 0 and json.loads(r.stdout)['markdown_files'] == 0
    (base / 'outside.md').write_text('# Outside', encoding='utf-8')
    assert_input_error(base / 'outside.md', 'outside.md', '--mermaid')
    (wiki / 'index.md').write_text('[outside](../outside.md)', encoding='utf-8')
    r = run_audit(wiki, '--json')
    assert r.returncode == 1
    data = json.loads(r.stdout)
    assert data['broken_local_links'][0]['target'] == '../outside.md'
    (wiki / 'index.md').write_text('[invalid](bad\0path.md)', encoding='utf-8')
    r = run_audit(wiki, '--json')
    assert r.returncode == 1
    data = json.loads(r.stdout)
    assert data['broken_local_links'][0]['target'] == 'bad\0path.md'
    subdir = wiki / 'pages'
    subdir.mkdir()
    (subdir / 'invalid.md').write_bytes(b'\xff')
    for options in ([], ['--json'], ['--mermaid']):
        assert_input_error(wiki, 'invalid.md', *options)
print('self-check passed: links, graph, owner metadata and scan errors')
