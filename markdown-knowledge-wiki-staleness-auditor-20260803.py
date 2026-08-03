import argparse,os,re,json,datetime
LINK=re.compile(r'\[[^\]]+\]\(([^)]+)\)')
def main(argv=None):
 ap=argparse.ArgumentParser(description='Audit a local Markdown knowledge wiki for broken local links and stale pages.')
 ap.add_argument('root'); ap.add_argument('--stale-days',type=int,default=90); ap.add_argument('--json',action='store_true'); ns=ap.parse_args(argv)
 now=datetime.datetime.now().timestamp(); broken=[]; stale=[]; files=0
 for dp,_,fs in os.walk(ns.root):
  for f in fs:
   if not f.endswith('.md'): continue
   files+=1; p=os.path.join(dp,f)
   age=(now-os.path.getmtime(p))/86400
   if age>ns.stale_days: stale.append({'file':p,'age_days':round(age,1)})
   txt=open(p,encoding='utf-8').read()
   for m in LINK.finditer(txt):
    target=m.group(1).split('#')[0]
    if target and not target.startswith(('http://','https://','mailto:')):
     q=os.path.normpath(os.path.join(dp,target))
     if not os.path.exists(q): broken.append({'file':p,'target':target})
 out={'markdown_files':files,'broken_local_links':broken,'stale_pages':stale,'score':max(0,100-10*len(broken)-2*len(stale))}
 print(json.dumps(out,indent=2) if ns.json else f"score={out['score']} broken={len(broken)} stale={len(stale)}")
 return 1 if broken else 0
if __name__=='__main__': raise SystemExit(main())
