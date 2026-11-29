"""Validate exported receipts and metrics offline; never call models or graders."""
import csv
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'DeepSeek三套完整汇总-20261129'
sys.path.insert(0,str(ROOT/'scoring'))
from workspace_reward import task_reward, POLICY_SHA256

read=lambda p:json.loads(p.read_bytes())
digest=lambda p:sha256(p.read_bytes()).hexdigest()
j=read(DATA/'完整汇总.json')
assert j['policy_sha256']==POLICY_SHA256
assert j['provider_requests']==j['grading_runs']==0
selected=j['selected'];history=j['history']
assert len(selected)==len({(r['system'],r['task']) for r in selected})==177
assert len(history)==len({(r['system'],r.get('stage'),r['attempt']) for r in history})==254
expected={'latte':('62.127793',40,17,436),'dshsp':('109.127169',59,40,718),'nbsp':('98.973434',59,34,714)}
for r in history+selected:
    score=DATA/r['bundled_score']
    assert digest(score)==r['score_sha256']
    g=read(score)
    assert g['task']==r['task']
    result=task_reward(difficulty=g['reward_difficulty'],passed=g['passed_verifiers'],total=g['total_verifiers'],
        strict_pass=g['strict_pass'],integrity_ok=g['integrity_ok'])
    assert result==Decimal(r['reward'])==Decimal(g['reward'])
    checks=[c for c in g['checks'] if c.get('category')=='P' or c.get('id','').startswith('P/')]
    assert len(checks)==1 and checks[0]['passed']==g['public_pass']==r['public']
    assert g['core_transform_cases_passed']==r['api_passed']
    assert g['core_transform_cases_total']==r['api_total']
for k,(reward,public,strict,api) in expected.items():
    rr=[r for r in selected if r['system']==k]
    assert len(rr)==59
    assert sum(r['core_total'] for r in rr)==1217
    assert sum(r['api_total'] for r in rr)==803
    assert sum(Decimal(r['reward']) for r in rr)==Decimal(reward)
    assert (sum(r['public'] for r in rr),sum(r['strict'] for r in rr),sum(r['api_passed'] for r in rr))==(public,strict,api)
    assert sum(r['unknown'] for r in rr)==0
    for r in rr:
        cost=(Decimal(r['input_tokens']-r['cache_tokens'])*Decimal('1.32')+Decimal(r['cache_tokens'])*Decimal('0.044')+Decimal(r['output_tokens'])*Decimal('3.96'))/1000000
        assert abs(cost-Decimal(r['estimated_peak_usd']))<Decimal('0.00000001')
    s=j['summaries'][k]
    assert (s['reward'],s['public'],s['strict'],s['api_passed'])==(reward,public,strict,api)
    assert abs(sum(r['e2e_seconds'] for r in rr)/59-s['e2e_mean'])<0.000001
    assert sum(Decimal(r['estimated_peak_usd']) for r in rr)==Decimal(s['estimated_peak_usd'])
assert sum(r['unknown'] for r in history)==10
for name,n in [('最终177题位.csv',177),('全部254条历史评分.csv',254),('公开检查逐题核验.csv',177)]:
    with (DATA/name).open(encoding='utf-8-sig',newline='') as f:assert len(list(csv.DictReader(f)))==n
assert len(list((DATA/'正式评分原件').glob('*.json')))==215
secret=re.compile(rb'(?i)sk-[a-z0-9_-]{24,}|gh[pousr]_[a-z0-9_]{20,}|github_pat_[a-z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|/home/horace|/mnt/c/Users|[A-Za-z]:[\\/]Users[\\/]')
for p in ROOT.rglob('*'):
    if p.is_file() and p.suffix in ('.md','.json','.csv','.svg'):
        assert not secret.search(p.read_bytes()),p.relative_to(ROOT)
manifest=ROOT/'SHA256SUMS'
entries={}
for line in manifest.read_text(encoding='utf-8').splitlines():
    h,name=line.split('  ',1)
    assert name not in entries
    entries[name]=h
    assert digest(ROOT/name)==h,name
assert set(entries)=={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p!=manifest}
print('Verified 177 unique selected cells, 254 historical scores, 215 byte-identical score receipts, P/API/reward/cost/E2E, ten historical unknowns and all exported file hashes. No provider or grading calls.')
