"""Fail when text that must stay private appears in a repository or a pull request.

The patterns come from the PRIVATE_NAME_PATTERNS secret: one Python regular
expression per line, blank lines and lines starting with # ignored. They are
never stored in a repository and never printed. A finding names only where it
is, so the public log doesn't repeat the text.

    python check_private_names.py --tree DIR [--log BASE..HEAD] [--event FILE]
    python check_private_names.py --texts FILE   # JSON list from the issues API
    python check_private_names.py --self-test
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

LIMIT = 50


def load_patterns(text):
    lines = [line.strip() for line in text.splitlines()]
    lines = [line for line in lines if line and not line.startswith('#')]
    try:
        return [re.compile(line) for line in lines]
    except re.error:
        # The error text quotes the pattern, so leave it out.
        raise SystemExit('PRIVATE_NAME_PATTERNS holds an invalid regular expression.') from None


def hits(patterns, text):
    return [n for n, line in enumerate(text.splitlines(), 1) if any(p.search(line) for p in patterns)]


def views(data):
    """The text of a file, plus the UTF-16 text that Windows programs hold."""
    if b'\0' not in data[:8000]:
        return [data.decode('utf-8', 'replace')]
    return [data.decode('latin-1')] + [data[i:].decode('utf-16-le', 'replace') for i in (0, 1)]


def git(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], check=True, capture_output=True).stdout


def check_tree(patterns, root):
    found = []
    for name in git(root, 'ls-files', '-z').decode('utf-8', 'replace').split('\0'):
        if not name:
            continue
        if hits(patterns, name):
            found.append('a file name in ' + (os.path.dirname(name) if not hits(patterns, os.path.dirname(name)) else 'the repository'))
            continue
        path = Path(root, name)
        if path.is_symlink() or not path.is_file():
            continue
        data = path.read_bytes()
        text = views(data)
        if len(text) == 1:
            found += ['%s:%d' % (name, n) for n in hits(patterns, text[0])]
        elif any(p.search(t) for t in text for p in patterns):
            found.append(name + ' (binary)')
    return found


def check_log(patterns, root, span):
    found = []
    for entry in git(root, 'log', '--format=%H%n%B%x00', span).decode('utf-8', 'replace').split('\0'):
        sha, _, message = entry.strip().partition('\n')
        if hits(patterns, message):
            found.append('the message of commit ' + sha[:12])
    return found


def check_event(patterns, event):
    pr = event.get('pull_request') or {}
    parts = {'title': pr.get('title'), 'description': pr.get('body'), 'branch name': (pr.get('head') or {}).get('ref')}
    return ["the pull request's " + k for k, v in parts.items() if hits(patterns, v or '')]


def check_texts(patterns, items):
    return [i.get('html_url', 'an item') for i in items
            if hits(patterns, i.get('title') or '') or hits(patterns, i.get('body') or '')]


def self_test():
    patterns = load_patterns('# comment\n\n\\bZQX[0-9]+\\b\n')
    with tempfile.TemporaryDirectory() as root:
        git(root, 'init', '-q')
        Path(root, 'a.txt').write_text('fine\nhost ZQX12 here\n', encoding='utf-8')
        Path(root, 'b.bin').write_bytes(b'\0\0' + 'xx ZQX7 '.encode('utf-16-le'))
        Path(root, 'c.txt').write_text('ZQXabc is not a match\n', encoding='utf-8')
        git(root, 'add', '-A')
        assert check_tree(patterns, root) == ['a.txt:2', 'b.bin (binary)']
        git(root, '-c', 'user.name=t', '-c', 'user.email=t@example.com', 'commit', '-qm', 'about ZQX3')
        assert len(check_log(patterns, root, 'HEAD')) == 1
    event = {'pull_request': {'title': 'ZQX1', 'body': None, 'head': {'ref': 'fix/a'}}}
    assert check_event(patterns, event) == ["the pull request's title"]
    assert check_texts(patterns, [{'title': 'x', 'body': 'a\nZQX1', 'html_url': 'u'}, {'title': 'x'}]) == ['u']
    print('Self-test passed.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--tree')
    parser.add_argument('--log')
    parser.add_argument('--event')
    parser.add_argument('--texts')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    patterns = load_patterns(os.environ.get('PRIVATE_NAME_PATTERNS', ''))
    if not patterns:
        raise SystemExit('PRIVATE_NAME_PATTERNS is empty: add the secret to this repository.')
    found = check_tree(patterns, args.tree) if args.tree else []
    if args.log:
        found += check_log(patterns, args.tree or '.', args.log)
    if args.event:
        found += check_event(patterns, json.loads(Path(args.event).read_text(encoding='utf-8')))
    if args.texts:
        found += check_texts(patterns, json.loads(Path(args.texts).read_text(encoding='utf-8')))
    if not found:
        return print('No private names found.')
    print('Private names found. Replace them with fictional ones (example.com, 192.0.2.x, SRV01) in:')
    for place in found[:LIMIT]:
        print('- ' + place)
    if len(found) > LIMIT:
        print('- and %d more' % (len(found) - LIMIT))
    sys.exit(1)


if __name__ == '__main__':
    main()
