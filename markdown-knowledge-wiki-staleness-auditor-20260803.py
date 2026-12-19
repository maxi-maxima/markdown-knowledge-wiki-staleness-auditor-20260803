import argparse
import datetime
import json
import os
import re
from pathlib import Path

LINK = re.compile(r'\[[^\]]+\]\(([^)]+)\)')
REMOTE_PREFIXES = ('http://', 'https://', 'mailto:')


def rel(root, path):
    return os.path.relpath(path, root).replace(os.sep, '/')


def node_id(label):
    return 'n' + re.sub(r'[^A-Za-z0-9_]', '_', label)


def frontmatter_owners(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != '---':
        return []
    owners = []
    for line in lines[1:]:
        if line.strip() == '---':
            break
        key, sep, value = line.partition(':')
        if not sep or key.strip().lower() not in {'owner', 'owners'}:
            continue
        value = value.strip().strip('[]')
        owners.extend(part.strip().strip('\'"') for part in value.split(',') if part.strip())
    return owners


def raise_walk_error(error):
    # os.walk otherwise skips unreadable directories, including the root.
    raise error


def read_page(path):
    try:
        return Path(path).read_text(encoding='utf-8')
    except UnicodeDecodeError as exc:
        raise ValueError(f'{path}: invalid UTF-8 at byte {exc.start}') from exc


def audit(root, stale_days, require_owner=False):
    now = datetime.datetime.now().timestamp()
    root_real = os.path.normcase(os.path.realpath(root))
    broken = []
    stale = []
    links = []
    missing_owners = []
    files = 0
    for dp, _, fs in os.walk(root, onerror=raise_walk_error):
        for f in fs:
            if not f.endswith('.md'):
                continue
            files += 1
            p = os.path.join(dp, f)
            source = rel(root, p)
            age = (now - os.path.getmtime(p)) / 86400
            if age > stale_days:
                stale.append({'file': p, 'age_days': round(age, 1)})
            txt = read_page(p)
            if require_owner and not frontmatter_owners(txt):
                missing_owners.append({'file': p})
            for m in LINK.finditer(txt):
                target = m.group(1).split('#')[0]
                if target and not target.startswith(REMOTE_PREFIXES):
                    q = os.path.normpath(os.path.join(dp, target))
                    target_rel = rel(root, q)
                    try:
                        target_real = os.path.normcase(os.path.realpath(q))
                        inside_root = os.path.commonpath((root_real, target_real)) == root_real
                        exists = inside_root and os.path.exists(target_real)
                    except (OSError, ValueError):
                        exists = False
                    links.append({'source': source, 'target': target_rel, 'exists': exists})
                    if not exists:
                        broken.append({'file': p, 'target': target})
    return {
        'markdown_files': files,
        'broken_local_links': broken,
        'stale_pages': stale,
        'missing_owners': missing_owners,
        'local_links': links,
        'score': max(0, 100 - 10 * len(broken) - 2 * len(stale) - 5 * len(missing_owners)),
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
    ap.add_argument('root', help='directory containing UTF-8 Markdown pages')
    ap.add_argument('--stale-days', type=int, default=90)
    ap.add_argument('--require-owner', action='store_true', help='Require owner or owners frontmatter on every Markdown page.')
    group = ap.add_mutually_exclusive_group()
    group.add_argument('--json', action='store_true')
    group.add_argument('--mermaid', action='store_true', help='Print a Mermaid graph of local wiki links.')
    ns = ap.parse_args(argv)
    try:
        out = audit(ns.root, ns.stale_days, ns.require_owner)
    except (OSError, ValueError) as exc:
        ap.error(f'cannot complete wiki audit: {exc}')
    if ns.json:
        print(json.dumps(out, indent=2))
    elif ns.mermaid:
        print(render_mermaid(out))
    else:
        print(f"score={out['score']} broken={len(out['broken_local_links'])} stale={len(out['stale_pages'])} owners_missing={len(out['missing_owners'])}")
    return 1 if out['broken_local_links'] or out['missing_owners'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
