"""Verify the published regrouping without provider or grader calls."""
import csv
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE / 'scoring'))
from workspace_reward import task_reward, SCORING_REVISION, POLICY_SHA256


def read_csv(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def h(p):
    return sha256(p.read_bytes()).hexdigest()


data = json.loads((HERE / 'source-distribution.json').read_bytes())
cells = read_csv(HERE / 'task-results-by-source.csv')
groups = read_csv(HERE / 'source-summary.csv')
assert len(cells) == len({(r['model'], r['task']) for r in cells}) == 177
assert len(groups) == 15
assert data['scoring_revision'] == SCORING_REVISION and data['policy_sha256'] == POLICY_SHA256
for r in cells:
    result = task_reward(difficulty=r['difficulty'], passed=int(r['core_passed']), total=int(r['core_total']),
                         strict_pass=r['strict'] == 'True', integrity_ok=r['integrity'] == 'True')
    assert result == Decimal(r['reward'])
for s in groups:
    rr = [r for r in cells if r['model'] == s['model'] and (s['source_family'] == 'Total' or r['source_family'] == s['source_family'])]
    assert len(rr) == int(s['tasks'])
    assert sum(Decimal(r['reward']) for r in rr) == Decimal(s['reward'])
    assert sum(int(r['api_passed']) for r in rr) == int(s['api_passed'])
    assert sum(int(r['api_total']) for r in rr) == int(s['api_total'])
    assert sum(int(r['max_reward']) for r in rr) == int(s['max_reward'])
    assert sum(r['strict'] == 'True' for r in rr) == int(s['strict_passed'])
    assert sum(Decimal(r['cost_estimate']) for r in rr) == Decimal(s['estimated_cost'])
    assert int(s['selected_unknown']) == 0
for model, expected in [('DeepSeek', '62.127793'), ('Qwen', '37.242974'), ('GLM', '79.094375')]:
    s = next(r for r in groups if r['model'] == model and r['source_family'] == 'Total')
    assert s['reward'] == expected and (int(s['tasks']), int(s['max_reward']), int(s['api_total'])) == (59, 138, 803)
for rel, digest in data['input_sha256'].items():
    assert h(REPO / rel) == digest, rel
for p in HERE.rglob('*'):
    if not p.is_file() or p.name == 'SHA256SUMS':
        continue
    if p.suffix in ['.json', '.csv', '.md', '.svg', '.py']:
        b = p.read_bytes()
        assert not re.search(rb'(?i)sk-[a-z0-9_-]{24,}|gh[pousr]_[a-z0-9_]{20,}|github_pat_[a-z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|/(?:home/horace|mnt/c/Users)|[a-zA-Z]:[\\/]Users[\\/]', b), p
    if p.suffix == '.svg':
        assert ElementTree.parse(p).getroot().tag.endswith('svg')
    if p.suffix == '.png':
        with Image.open(p) as im:
            assert im.width >= 1000 and im.height >= 500
            im.verify()
text = (HERE / 'README.md').read_text(encoding='utf-8')
for url in re.findall(r'\]\(([^)]+)\)', text):
    if not url.startswith(('https:', 'http:', '#')):
        assert (HERE / unquote(urlsplit(url).path)).exists(), url
for line in (HERE / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
    digest, rel = line.split('  ', 1)
    assert h(HERE / rel) == digest, rel
print('PASS: 177 unique cells, 15 source/model summaries, frozen reward policy, unchanged inputs, assets, links, redaction scan and hashes.')
