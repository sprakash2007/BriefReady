"""Run 16 workflows at 10 viewport widths. Each gets a fresh Chromium profile."""
import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import time
from playwright.sync_api import sync_playwright
from local_site import serve

ROOT = Path(__file__).resolve().parents[1]
WIDTHS = [320, 360, 375, 390, 430, 600, 768, 900, 1024, 1366]
CASES = {
    'conflict': 'Build an online store. Include online payments. No online payments. No login. Maybe gallery.',
    'optional': 'Make a website. No login or payments. Maybe gallery.',
    'exclude': 'Build a one-page bakery website. No login. No online payments. Budget ₹15,000.',
    'reel': '30 sec ki reel chahiye, footage main bhejunga, captions optional hain',
    'followup': 'Ek reel chahiye. Raw footage main dunga. 30 sec ka banana. Captions optional hain.',
    'runtime': 'Mujhe ek reel chahiye, raw footage hum denge, final video 30 sec ka rakho, subtitles optional hain.',
    'hindi': '30 सेकंड की रील चाहिए। फुटेज मैं भेजूंगा। कैप्शन वैकल्पिक हैं। म्यूजिक नहीं चाहिए।',
    'conversion': 'Edit a reel. 5 min footage ko 30 sec ki reel mein convert karna hai.',
    'answer': 'Build a bakery website. Add a cake enquiry form. No online payments.',
    'versions': 'Build a one-page bakery website. Add a cake enquiry form. No online payments. Budget ₹15,000.',
    'plain': 'Edit a video. Raw footage 5 minutes. Final cut 30 seconds. No captions.',
    'hinglish45': 'Mujhe 45 sec ki reel chahiye, footage aap provide karna, captions nahi chahiye, music optional hai.',
    'reversed': 'Edit a 45 sec reel from 15 mins of footage. No music.',
    'photography': 'Shoot 25 product photos. We supply the products. Retouching optional. No video. Budget ₹7,500.',
    'notes': 'Build a bakery website. No online payments. Budget ₹15,000.',
    'edge': 'Build a website. No login. <img src=x onerror=alert(1)>',
}
def digest(data):
    return hashlib.sha256(data).hexdigest()

def one(p, name, text, w, url, row):
    errors = []
    p.on('pageerror', lambda e: errors.append(str(e)))
    p.on('dialog', lambda d: (errors.append('unexpected dialog'), d.dismiss()))
    p.set_default_timeout(6000)
    l = p.locator
    click = p.click
    def b(label):
        return p.get_by_role('button', name=label, exact=True)
    def width():
        assert p.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
    def download(button):
        with p.expect_download() as event:
            button.click()
        return event.value.path().read_bytes()
    def save(label):
        click('#saveApproval')
        l('.versionField').fill(label)
        l("#content select").select_option("approved")
        b('Save approved version').click()
    def scope():
        click('#scopeCheck')
        assert l('.scopeGroup').count() == 3
        assert l('#modal').evaluate('e => e.scrollWidth<=e.clientWidth+1')
        width()
    def go(phrase):
        l('.scopeCard').filter(has_text=phrase).first.locator('button').click()
        assert phrase in l('.evidenceLine').inner_text()
        assert l('#quotation mark').inner_text() == phrase
        assert l('.located').count() == 1
    p.goto(url)
    width()
    if name == 'edge':
        for bad in ['', '123', '!' * 5, 'a' * 5001]:
            l('#request').fill(bad)
            click('#requestForm .primary')
            assert l('#error').inner_text()
        p.evaluate("""localStorage.setItem('briefready.r3.approved.bad','{')""")
        p.evaluate("""sessionStorage.setItem('briefready.r3.draft','{"draft":{"items":[]}}')""")
        p.reload()
        l('#request').wait_for()
        click('#versions')
        assert 'skipped' in l('#content').inner_text().lower()
        click('#close')
    l('#request').fill(text)
    click('#requestForm .primary')
    l('#workspace').wait_for()
    assert text in l('#quotation').inner_text()
    scope()
    if name == 'conflict':
        assert l('.scopeGroup').first.locator('.scopeCard').count() == 2
        go('No online payments')
        click('.located')
        assert l('.conflict').count() == 0 and '2 excluded' in l('#scopeCounts').inner_text()
        click('#undo')
        assert l('.conflict').count() == 1
        scope()
        go('No online payments')
        click('.located')
    elif name == 'optional':
        go('Maybe gallery')
        l('.located select').select_option('task')
        assert '0 to clarify' in l('#scopeCounts').inner_text()
        assert p.evaluate("tasks().some(i=>i.key==='gallery')")
    elif name == 'exclude':
        go('No login')
        l('.located textarea').fill('Login and social sign-in')
        scope()
        assert 'Login and social sign-in' in l('#content').inner_text()
        click('#close')
    else:
        click('#close')
    if name in ['reel','followup','runtime','hindi','conversion','plain']:
        assert p.evaluate("""tasks().length===1 && state.items.some(i=>i.key==='runtime'&&i.kind==='fact'&&i.text.includes('30'))""")
        if name in ['conversion','plain']:
            assert p.evaluate("state.items.some(i=>i.key==='sourceLength'&&i.text.includes('5'))")
        else:
            assert p.evaluate("""state.items.some(i=>i.key==='footage'&&i.text.startsWith('Client supplies')) &&
               questions().some(i=>i.key==='captions') && !tasks().some(i=>i.key==='captions')""")
        if name in ('hindi','plain'):
            assert '1 excluded' in l('#scopeCounts').inner_text()
    if name == 'answer':
        click('[data-view="questions"]')
        b('Answer').first.click()
        l('.answer').fill('Only send an enquiry. We will confirm by phone.')
        b('Save answer').click()
        assert l('.answerLabel').count() == 1
    if name == 'notes':
        click('#saveApproval')
        l('.versionField').fill('Proposal')
        l('#content textarea').fill('Internal notes are private to this browser.')
        b('Save draft version').click()
        click('#versions')
        assert l('.saved .status').inner_text()=='Draft'
        b('Mark approved').click()
        assert l('.saved .status').inner_text()=='Approved'
        click('#close')
        click('#analyse')
        l('#content textarea').fill('Add a gallery.')
        b('Review changes').click()
        b('Apply changes').click()
        click('#saveApproval')
        l('.versionField').fill('New photos')
        b('Save draft version').click()
        p.reload()
        click('#versions')
        assert l('.saved .status').all_inner_texts()==['Draft','Approved']
        b('Compare versions').click()
        assert l('#modal').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
        assert not l('#includeNote').is_checked()
        assert 'Internal notes' not in download(b('Download change log (.md)')).decode()
        l('#includeNote').check()
        raw=download(b('Download change log (.md)'))
        log=raw.decode()
        assert 'Internal notes' in log and 'Proposal · Approved' in log and 'New photos · Draft' in log
        assert 'Excluded · Online payments' in log and '15,000' in log and 'gallery' in log.lower()
        row['change_log_sha256']=digest(raw)
        click('#close')
    if name == 'versions':
        save('Enquiry')
        save(' enquiry ')
        assert 'already saved' in l('#content').inner_text()
        click('#close')
        for i in range(2):
            click('#analyse')
            l('#content textarea').fill('Reserve the slot immediately. Budget ₹25,000.')
            b('Review changes').click()
            if not i:
                assert not l('.warning input').first.is_checked()
                b('Apply changes').click()
            else:
                assert 'already saved' in l('#modalTitle').inner_text()
                b('Done').click()
        save('Booking')
        p.reload()
        click('#versions')
        b('Compare versions').click()
        raw = download(b('Download change log (.md)'))
        diff = raw.decode().split('## Reply history')[0]
        assert 'enquiry form' in diff and 'reservation form' in diff
        assert '15,000' in diff and '25,000' not in diff and 'Excluded · Online payments' in diff
        row['change_log_sha256'] = digest(raw)
        click('#close')
        click('#versions')
        b('Reopen').last.click()
        b('Continue').click()
        assert p.evaluate("tasks().some(i=>i.text.includes('enquiry'))&&!state.messages")
    width()
    click('[data-view="tasks"]')
    box = l('#panel input[type=checkbox]').first
    box.check()
    p.reload()
    assert box.is_checked()
    scope()
    l('#content .scopeSteps .primary').click()
    fmt = 'md' if WIDTHS.index(w)%2 else 'txt'
    if fmt == 'md':
        b('Markdown').click()
    expected = l('.preview').input_value()
    data = download(b('Download .' + fmt))
    assert expected == data.decode('utf8') and '[x]' in expected
    if name == 'notes':
        assert 'Internal notes' not in expected and 'gallery' in expected.lower()
    if name == 'photography':
        assert 'Shoot 25 product photos' in expected and '[x] Shoot' in expected and 'Video' in expected
    if name == 'hinglish45':
        assert '[x] Create a reel' in expected and 'Editor sources the footage' in expected
        assert 'Final runtime · 45 sec' in expected and 'Captions' in expected
        assert p.evaluate('''tasks().length===1 && state.items.some(i=>i.key==='captions'&&i.kind==='out') && questions().some(i=>i.key==='music')''')
    if name == 'reversed':
        assert '[x] Edit the reel' in expected and 'Source length · 15 mins' in expected
        assert 'Final runtime · 45 sec' in expected and p.evaluate('tasks().length===1')
    if name == 'exclude':
        assert 'Login and social sign-in' in expected
    if name == 'answer':
        assert 'confirm by phone' in expected
    if name == 'conflict':
        assert 'Conflicting instructions' not in expected
    if name == 'edge':
        assert l('#workspace img[src=x]').count() == 0
    width()
    assert not errors, errors
    row.update(format=fmt, export_sha256=digest(data), status='PASS')

def batch(job):
    width, url = job
    rows = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None)
        for name, text in CASES.items():
            row = dict(case=name,width=width,browser=browser.version,status='FAIL')
            start = time.perf_counter()
            page = browser.new_page(viewport={'width':width,'height':820},accept_downloads=True)
            try:
                one(page,name,text,width,url,row)
            except Exception as exc:
                import traceback
                row['error'] = traceback.format_exc()[-1600:]
                print(width,name,'FAIL',repr(exc)[:150],flush=True)
            finally:
                page.context.close()
            row['seconds'] = round(time.perf_counter()-start,3)
            rows.append(row)
        browser.close()
    print(width,sum(x['status']=='PASS' for x in rows),'/',len(rows),flush=True)
    return rows

if __name__ == '__main__':
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--workers',type=int,default=3)
    arg.add_argument('--out',type=Path,default=Path('acceptance.json'))
    arg.add_argument('--widths',default=','.join(map(str,WIDTHS)))
    opts=arg.parse_args()
    index=ROOT/'public'/'index.html'
    meta = dict(build_sha256=digest(index.read_bytes()), started_utc=dt.datetime.now(dt.timezone.utc).isoformat(),
                source='public/index.html via local HTTP',cases=CASES)
    with serve() as url, cf.ThreadPoolExecutor(max_workers=opts.workers) as pool:
        rows=[row for batch_rows in pool.map(batch,[(int(w),url) for w in opts.widths.split(',')]) for row in batch_rows]
    meta.update(finished_utc=dt.datetime.now(dt.timezone.utc).isoformat(),results=rows,passed=sum(r['status']=='PASS' for r in rows),total=len(rows))
    opts.out.write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(meta['passed'],'/',len(rows),'passed')
    raise SystemExit(int(meta['passed']!=len(rows)))
