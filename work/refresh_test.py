import tempfile, sys, csv, json, shutil, subprocess
from pathlib import Path

W = Path(__file__).parent.resolve()
R = W.parent / 'outputs/ai-business-lab'
home = Path(tempfile.mkdtemp(dir=W, prefix='refresh-check-'))
tool = R / 'tools/rescore.py'


def rec(p):
    with p.open(encoding='utf-8-sig', newline='') as h:
        return list(csv.DictReader(h))


def wr(p, rows):
    with p.open('w', encoding='utf-8-sig', newline='') as h:
        d = csv.DictWriter(h, fieldnames=list(rows[0]), lineterminator='\n')
        d.writeheader()
        d.writerows(rows)


def run(p, q, ok=True):
    a = subprocess.run(
        [sys.executable, '-B', str(tool), '--project', str(p), '--out', str(q)],
        capture_output=True,
        text=True,
    )
    assert (a.returncode == 0) == ok, (a.stdout, a.stderr)


run(R, home / 'base')
for path in [
    'research/raw_demand_signals.csv',
    'research/strict_sample.csv',
    'opportunities/sensitivity.csv',
    'research/demand_clusters.json',
]:
    assert (R / path).read_bytes() == (home / 'base' / path).read_bytes(), path
db = 'opportunities/opportunity_database.csv'
rr = 'research/raw_demand_signals.csv'
src = 'research/sources.jsonl'
prior = rec(R / db)
current = rec(home / 'base' / db)
for item in prior:
    item['report'] = ''
assert prior == current
run(R, home / 'base', ok=False)
# Simulate removing one real non-cited row, restoring it and changing an internal priority assumption.
sel = next(k for k in prior[0]['demand_ids'].split() if not any(k in row['key_sources'] for row in prior))
p = home / 'base'
wr(p / rr, [r for r in rec(p / rr) if r['demand_id'] != sel])
(p / src).write_text(
    ''.join(x + '\n' for x in (p / src).read_text().splitlines() if json.loads(x)['source_id'] != sel)
)
run(p, home / 'minus')
row = rec(home / 'minus' / 'opportunities/review_queue.csv')[0]
assert row['removed_ids'] == sel and row['new_total'] == '76'
for f in [rr, src]:
    shutil.copyfile(R / f, home / 'minus' / f)
run(home / 'minus', home / 'plus')
assert rec(home / 'plus' / 'opportunities/review_queue.csv')[0]['added_ids'] == sel
sample = rec(p / db)
sample[0]['differentiation_score'] = '10'
sample[0]['evidence_confidence'] = '低'
wr(p / db, sample)
run(p, home / 'sensitivity')
assert rec(home / 'sensitivity' / 'opportunities/review_queue.csv')[0]['review'].startswith('证据不足')
sample[0]['demand_score'] = '26'
wr(p / db, sample)
run(p, home / 'bad', ok=False)
print(
    'verified refresh, source equality, score equality, remove/add, protection from overwrite, confidence guard, invalid score'
)
