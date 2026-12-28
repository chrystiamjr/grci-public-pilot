"""Validate a single synthetic Markdown addition using Git objects only."""
import hashlib
import os
import re
from subprocess import check_output

path = 'docs/ac006-webhook-test.md'
expected = 'b67742aadcebbac3e5f0c49efdf55c9c6acd68e4dbfb16c43a24bae50d0ea5e0'
head = os.environ['PR_HEAD']
if not re.fullmatch('[0-9a-f]{40}', head):
    raise SystemExit('Invalid pull request revision')

changes = check_output(['git', 'diff', '--no-renames', '--name-status', '-z', 'HEAD', head, '--'])
if changes != b'A\0' + path.encode() + b'\0':
    raise SystemExit('Only the new Markdown sample is allowed')
if not check_output(['git', 'ls-tree', head, '--', path]).startswith(b'100644 blob '):
    raise SystemExit('The sample must be a regular non-executable file')

blob = head + ':' + path
if int(check_output(['git', 'cat-file', '-s', blob])) != 128:
    raise SystemExit('Expected exactly 128 bytes')
data = check_output(['git', 'cat-file', 'blob', blob])
try:
    title = data.decode('utf-8').split('\n', 1)[0]
except UnicodeDecodeError:
    raise SystemExit('Expected UTF-8') from None
if not title.startswith('# ') or not title[2:].strip():
    raise SystemExit('Expected a nonempty Markdown title')
if hashlib.sha256(data).hexdigest() != expected:
    raise SystemExit('The sample differs from the approved document')
