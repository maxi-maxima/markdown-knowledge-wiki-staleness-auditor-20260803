import subprocess,sys,json
r=subprocess.run([sys.executable,'markdown-knowledge-wiki-staleness-auditor-20260803.py','examples/wiki','--json'],capture_output=True,text=True)
assert r.returncode==1
data=json.loads(r.stdout); assert len(data['broken_local_links'])==1
print('self-check passed: detected broken local wiki link')
