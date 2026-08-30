import subprocess,sys,json
r=subprocess.run([sys.executable,'markdown-knowledge-wiki-staleness-auditor-20260803.py','examples/wiki','--json'],capture_output=True,text=True)
assert r.returncode==1
data=json.loads(r.stdout); assert len(data['broken_local_links'])==1
r=subprocess.run([sys.executable,'markdown-knowledge-wiki-staleness-auditor-20260803.py','examples/wiki','--mermaid'],capture_output=True,text=True)
assert r.returncode==1
assert 'graph TD' in r.stdout and 'missing.md' in r.stdout
r=subprocess.run([sys.executable,'markdown-knowledge-wiki-staleness-auditor-20260803.py','examples/wiki','--require-owner','--json'],capture_output=True,text=True)
assert r.returncode==1
data=json.loads(r.stdout); assert data['missing_owners'][0]['file'].endswith('index.md')
assert data['score'] == 85
print('self-check passed: detected broken local wiki link, Mermaid graph, and missing owner metadata')
