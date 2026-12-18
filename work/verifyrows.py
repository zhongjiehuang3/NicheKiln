from core import *

M = load('checks/finalmatching.jsonl')
log = []
for x in M:
    s = by_id[x['source_id']]
    assert x['reader_line'] == s['reader_line']
    assert x['original_url_match'] and x['excerpt_on_line'] and x['published'] == (s['published'] or '')
    d = dict(
        source_id=x['source_id'],
        retrieved=s['retrieved'],
        url_check='原链接与读取返回相符',
        excerpt_check='按行及短摘归一匹配',
        reader_line=s['reader_line'],
        published=s['published'],
        date_check=x['date_check'],
        date_fragment=x['date_fragment'],
        date_note=s['date_note'],
    )
    log.append(d)
s = by_id['E145']
log.append(
    dict(
        source_id='E145',
        retrieved=s['retrieved'],
        url_check='WDI API 查看响应',
        excerpt_check='指标代码和33条响应校验',
        reader_line='',
        published='',
        date_check='数据库更新，非发布日期',
        date_fragment='2026-11-11',
        date_note=s['date_note'],
    )
)
putcsv(R / 'verification_log.csv', sorted(log, key=lambda x: x['source_id']))
assert len(log) == len(srcs)
print(Counter(x['date_check'] for x in log))
