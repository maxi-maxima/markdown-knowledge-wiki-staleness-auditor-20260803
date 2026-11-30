import json
import subprocess
import sys
import tempfile
from pathlib import Path

r=subprocess.run([sys.executable,'markdown-knowledge-wiki-staleness-auditor-20260803.py','examples/wiki','--stale-days','36500','--json'],capture_output=True,text=True)
assert r.returncode==1
data=json.loads(r.stdout); assert len(data['broken_local_links'])==1
r=subprocess.run([sys.executable,'markdown-knowledge-wiki-staleness-auditor-20260803.py','examples/wiki','--stale-days','36500','--mermaid'],capture_output=True,text=True)
assert r.returncode==1
assert 'graph TD' in r.stdout and 'missing.md' in r.stdout
r=subprocess.run([sys.executable,'markdown-knowledge-wiki-staleness-auditor-20260803.py','examples/wiki','--stale-days','36500','--require-owner','--json'],capture_output=True,text=True)
assert r.returncode==1
data=json.loads(r.stdout); assert data['missing_owners'][0]['file'].endswith('index.md')
assert data['score'] == 85
with tempfile.TemporaryDirectory() as d:
    base = Path(d)
    wiki = base / 'wiki'
    wiki.mkdir()
    (base / 'outside.md').write_text('# Outside', encoding='utf-8')
    (wiki / 'index.md').write_text('[outside](../outside.md)', encoding='utf-8')
    r = subprocess.run([sys.executable, 'markdown-knowledge-wiki-staleness-auditor-20260803.py', str(wiki), '--json'], capture_output=True, text=True)
    assert r.returncode == 1
    data = json.loads(r.stdout)
    assert data['broken_local_links'][0]['target'] == '../outside.md'
    (wiki / 'index.md').write_text('[invalid](bad\0path.md)', encoding='utf-8')
    r = subprocess.run([sys.executable, 'markdown-knowledge-wiki-staleness-auditor-20260803.py', str(wiki), '--json'], capture_output=True, text=True)
    assert r.returncode == 1
    data = json.loads(r.stdout)
    assert data['broken_local_links'][0]['target'] == 'bad\0path.md'
print('self-check passed: detected broken, escaping, and invalid links, Mermaid graph, and missing owner metadata')
