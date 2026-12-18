import json, subprocess, urllib.robotparser, urllib.parse, pathlib, re, time

rows = [json.loads(l) for l in open("work/cases.jsonl")]
byhost = {}
for t in rows:
    if t["published"] or not t["key"].startswith(('mt1.', 'xl2.', 'gt3.', 'cn1.')):
        continue
    u = t["url"]
    byhost.setdefault(urllib.parse.urlsplit(u).netloc, []).append(t)


def get(u):
    proc = subprocess.run(
        [
            "curl",
            "--silent",
            "--show-error",
            "--max-time",
            "14",
            "--user-agent",
            "ResearchEvidenceCheck/1.0",
            "--max-filesize",
            "4000000",
            "--write-out",
            "\\n%{http_code}",
            u,
        ],
        capture_output=True,
    )
    s, c = proc.stdout.decode('utf-8', 'replace').rsplit('\n', 1)
    if c != '200':
        return '', c
    return s, c


out = {}
for h, rr in byhost.items():
    txt, c = get('https://' + h + '/robots.txt')
    robot = urllib.robotparser.RobotFileParser()
    robot.parse(txt.splitlines())
    for t in rr:
        u = t['url']
        key = t['key']
        if c != '200' or not robot.can_fetch("ResearchEvidenceCheck", u):
            out[key] = {'skipped': 'robots or status ' + c}
            continue
        time.sleep(1.1)
        s, status = get(u)
        if not s or re.search(
            '<title>[^<]*(?:security verification|Just a moment|安全验证|Captcha|Access denied)', s, re.I
        ):
            out[key] = {'skipped': 'page status ' + status}
            continue
        hits = re.findall(
            r'(?:datePublished["\s:]+|published_time[^\d]{0,30}|<time.{0,120}?datetime="|[ ]title=")(20\d\d[-/]\d\d[-/]\d\d[^"<>\n]{0,20})',
            s,
            re.I,
        )
        out[key] = {'status': status, 'times': list(dict.fromkeys(hits))[:3]}
        print(key, out[key], flush=True)
pathlib.Path('work/checks/missingdates.json').write_text(json.dumps(out, ensure_ascii=False, indent=2))
