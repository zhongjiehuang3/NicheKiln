"""Build only the research deliverables and verify them after extraction."""

import sys, subprocess, tempfile, hashlib, zipfile, re, shutil
from pathlib import Path

work = Path(__file__).resolve().parent
out = work.parent / 'outputs'
root = out / 'ai-business-lab'


def permitted(f):
    return (
        f.is_file()
        and not f.is_symlink()
        and f != root / 'MANIFEST.sha256'
        and not any(s.startswith('.') or s == '__pycache__' for s in f.relative_to(root).parts)
        and f.suffix in {'.csv', '.json', '.jsonl', '.md', '.xlsx', '.pdf', '.png', '.py', '.sha256'}
    )


files = sorted(t for t in root.rglob('*') if permitted(t))
assert len(files) >= 51


def digest(t):
    return hashlib.sha256(t.read_bytes()).hexdigest()


for t in files:
    if t.suffix in ('.csv', '.json', '.jsonl', '.md', '.py'):
        body = t.read_text(encoding='utf-8-sig')
        assert not re.search(
            r'(/Users/|turn\d{1,4}(?:view|search)\d+|cite|[^\s]+@[\w.-]+\.(?:org|com|cn|uk)\b|[^\s]{7}[?&]search_id=|<UNVERIFIED>)',
            body,
        ), t
    if t.suffix == '.md':
        prev = None
        for n, line in enumerate(body.splitlines(), 1):
            if line.startswith('|'):
                bars = len(re.findall(r'(?<!\\)\|', line))
                assert prev is None or bars == prev, (t, n, bars, prev)
                prev = bars
            else:
                prev = None
    if t.suffix == '.py':
        compile(t.read_bytes(), t.name, 'exec')
manifest = root / 'MANIFEST.sha256'
manifest.write_text(
    ''.join(f'{digest(f)}  {f.relative_to(root).as_posix()}\n' for f in files), encoding='utf8'
)
archive = out / 'ai-business-lab.zip'
files.append(manifest)
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as pack:
    for f in files:
        pack.write(f, f.relative_to(out).as_posix())
with zipfile.ZipFile(archive) as pack:
    assert not pack.testzip() and len(pack.namelist()) == len(set(pack.namelist())) == len(files)
    assert all(x.startswith('ai-business-lab/') and '..' not in x.split('/') for x in pack.namelist())
    copy = Path(tempfile.mkdtemp(prefix='qa_extract_', dir=work))
    pack.extractall(copy)
    print(len(files), 'files, digest', digest(archive), 'bytes', archive.stat().st_size, flush=True)
    for f in files:
        assert f.read_bytes() == (copy / f.relative_to(out)).read_bytes()
    p = copy / root.name

    def run(*args):
        return subprocess.run(
            [sys.executable, '-B', *args], cwd=p, capture_output=True, text=True, check=True
        )

    again = run('tools/rescore.py', '--out', str(copy / 'rescored'))
    assert (copy / 'rescored/opportunities/sensitivity.csv').read_bytes() == (
        p / 'opportunities/sensitivity.csv'
    ).read_bytes()
    for args in [('tools/validate.py', '--integrity'), ('tools/recalculate.py',), ('tools/pilot.py',)]:
        print(run(*args).stdout.strip())
    for args, expected in [
        (['D225', 'E146'], 2),
        (['--topic', 'SKU', '--fit', 'K'], 5),
        (['--strict'], 127),
        (['--market', 'CN', '--pay', 'P'], 4),
    ]:
        rows = run('tools/lookup.py', *args, '--format', 'jsonl')
        assert len(rows.stdout.splitlines()) == expected
    print(run('zh/tools/validate.py', '--integrity').stdout.strip())
    print("All offline tools run from clean copied package.")
    shutil.rmtree(copy)
