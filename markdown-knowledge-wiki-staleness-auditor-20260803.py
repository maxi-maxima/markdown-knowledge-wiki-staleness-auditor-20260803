import argparse
import datetime
import json
import os
import re

LINK = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
REMOTE_PREFIXES = ('http://', 'https://', 'mailto:')


def rel(root, path):
    return os.path.relpath(path, root).replace(os.sep, '/')


def node_id(label):
    return 'n' + re.sub(r'[^A-Za-z0-9_]', '_', label)


def audit(root, stale_days):
    now = datetime.datetime.now().timestamp()
    broken = []
    stale = []
    links = []
    files = 0
    for dp, _, fs in os.walk(root):
        for f in fs:
            if not f.endswith('.md'):
                continue
            files += 1
            p = os.path.join(dp, f)
            source = rel(root, p)
            age = (now - os.path.getmtime(p)) / 86400
            if age > stale_days:
                stale.append({'file': p, 'age_days': round(age, 1)})
            txt = open(p, encoding='utf-8').read()
            for m in LINK.finditer(txt):
                target = m.group(1).split('#')[0]
                if target and not target.startswith(REMOTE_PREFIXES):
                    q = os.path.normpath(os.path.join(dp, target))
                    target_rel = rel(root, q)
                    exists = os.path.exists(q)
                    links.append({'source': source, 'target': target_rel, 'exists': exists})
                    if not exists:
                        broken.append({'file': p, 'target': target})
    return {
        'markdown_files': files,
        'broken_local_links': broken,
        'stale_pages': stale,
        'local_links': links,
        'score': max(0, 100 - 10 * len(broken) - 2 * len(stale)),
    }


def render_mermaid(report):
    lines = ['graph TD']
    for link in report['local_links']:
        src = node_id(link['source'])
        dst = node_id(link['target'])
        lines.append(f'  {src}["{link["source"]}"] --> {dst}["{link["target"]}"]')
        if not link['exists']:
            lines.append(f'  class {dst} broken')
    if len(lines) == 1:
        lines.append('  empty["no local wiki links found"]')
    if report['broken_local_links']:
        lines.append('  classDef broken fill:#ffe5e5,stroke:#b42318,color:#111')
    return '\n'.join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description='Audit a local Markdown knowledge wiki for broken local links and stale pages.')
    ap.add_argument('root')
    ap.add_argument('--stale-days', type=int, default=90)
    group = ap.add_mutually_exclusive_group()
    group.add_argument('--json', action='store_true')
    group.add_argument('--mermaid', action='store_true', help='Print a Mermaid graph of local wiki links.')
    ns = ap.parse_args(argv)
    out = audit(ns.root, ns.stale_days)
    if ns.json:
        print(json.dumps(out, indent=2))
    elif ns.mermaid:
        print(render_mermaid(out))
    else:
        print(f"score={out['score']} broken={len(out['broken_local_links'])} stale={len(out['stale_pages'])}")
    return 1 if out['broken_local_links'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
