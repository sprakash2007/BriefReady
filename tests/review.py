"""Real browser checks for the merged UI. Uses fictional data in fresh temporary contexts."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from local_site import serve

def verify(browser, url, width):
    p = browser.new_page(viewport={'width':width, 'height':760})
    errors = []
    p.on('pageerror',lambda exc:errors.append(str(exc)))
    p.set_default_timeout(7500)
    p.goto(url)
    q,click,js = p.locator,p.click,p.evaluate
    def btn(txt):
        return p.get_by_role('button', name=txt, exact=True)
    def fits():
        assert js('document.documentElement.scrollWidth<=innerWidth+1')
        assert js('!modal.open || modal.scrollWidth<=modal.clientWidth+1')
    def generate():
        click('#requestForm .primary')
        q('#workspace').wait_for()
        fits()
    def fetch(button):
        with p.expect_download() as d:
            button.click()
        return d.value.path().read_text(encoding='utf8')
    def start(which):
        click('#trialBtn')
        q('#content select').select_option(which)
        btn('Start timed trial').click()
        assert q('#trialBanner').is_visible()
        assert not q('#versions').is_visible()
        fits()
    def choose_outcome(result):
        click('#finishTrial')
        q('#content select').select_option(result)
        fits()
        btn('Save attempt').click()
        assert not q('#trialBanner').is_visible()
        fits()

    assert q('[data-demo]').count()==5
    for index in range(5):
        click('[data-demo="'+str(index)+'"]')
        assert q('#request').input_value()==js('examples['+str(index)+']')
    q('#request').fill('Build a website for the book club. No login.')
    start('reel')
    click('#finishTrial')
    assert q('#content option[value=unaided]').count()==0
    btn('Discard trial').click()
    btn('Continue').click()
    assert q('#request').input_value().endswith('No login.')
    assert js('trialRows().length===0')
    generate()
    if width<=900:
        click('#jumpReview')
        assert js('document.activeElement.dataset.view==="review"')
        click('#jumpReply')
        assert js('document.activeElement.id==="analyse"')
    click('[data-view=tasks]')
    q('#panel input').first.check()
    baseline=js('brief()')
    start('bakery')
    generate()
    p.reload()
    assert q('#trialBanner').is_visible() and 'cake enquiry' in q('#quotation').inner_text()
    click('#preview')
    btn('Markdown').click()
    data=fetch(btn('Download .md'))
    assert '15,000' in data and 'Online payments' in data and 'Login' in data
    assert js('trial.download.missing')==0
    click('#close')
    choose_outcome('unaided')
    assert js('brief()')==baseline and js('view==="tasks"')
    assert q('#panel input').first.is_checked()
    assert js('trialRows()[0].result')=='unaided'
    click('#close')

    start('reel')
    generate()
    assert js("tasks().length===1 && tasks()[0].key==='reel'")
    q('.grey select').first.select_option('task')
    click('#preview')
    assert 'Editor sources the footage' in fetch(btn('Download .txt'))
    assert js('trial.download.missing')==1
    click('#close')
    choose_outcome('incomplete')
    assert js('brief()')==baseline
    log=fetch(btn('Download log (.md)'))
    assert 'Correct without help' in log and 'Incomplete or incorrect' in log
    assert 'book club' not in log and 'No login' not in log and 'cake enquiry' not in log
    btn('Clear log').click()
    btn('Continue').click()
    assert js('trialRows().length')==0
    click('#close')
    start('bakery')
    choose_outcome('unverified')
    assert js('trialRows()[0].missing') is None
    assert js('trialRows()[0].format')=='none'
    click('#close')
    assert js('brief()')==baseline

    # Legacy records have no explicit approval flag. A stale tab must not delete a newer record.
    js("localStorage.setItem(prefix+'old',JSON.stringify({time:1234,draft:state,name:'Old'}))")
    p.reload()
    click('#versions')
    assert q('.saved .status').inner_text()=='Approved'
    btn('Mark as draft').click()
    assert q('.saved .status').inner_text()=='Draft'
    btn('Delete').click()
    js("localStorage.setItem(prefix+'old',JSON.stringify({time:5678,draft:state,name:'New'}))")
    btn('Continue').click()
    assert 'another tab' in q('#content').inner_text()
    assert q('.saved strong').inner_text()=='New'
    btn('Delete').click()
    btn('Continue').click()
    assert js('loadVersions().rows.length')==0
    click('#close')
    # Long labels, notes, cancellation and quota rejection.
    click('#saveApproval')
    q('.versionField').fill('X'*60)
    q('#content textarea').fill('<em>Private note</em>'+'Q'*272)
    btn('Save draft version').click()
    click('#versions')
    assert q('.saved em').count()==0 and '<em>' in q('.saved').inner_text()
    fits()
    btn('Mark approved').click()
    btn('Delete').click()
    btn('Cancel').click()
    assert js('loadVersions().rows.length')==1
    js("""const origSet=Storage.prototype.setItem;
        Storage.prototype.setItem=function(key,value){
          if(this===localStorage)throw Error('Quota');
          return origSet.call(this,key,value);
        }; void 0""")
    click('#saveApproval')
    q('.versionField').fill('Quota')
    btn('Save draft version').click()
    assert 'Could not save' in q('#content').inner_text()
    assert js('loadVersions().rows.length')==1
    click('#close')
    start('bakery')
    click('#finishTrial')
    btn('Save attempt').click()
    assert 'Could not save' in q('#content').inner_text()
    assert 'Unverified' in fetch(btn('Download attempt'))
    btn('Discard trial').click()
    btn('Continue').click()
    assert js('brief()')==baseline
    js("Object.defineProperty(window,'sessionStorage',{get(){throw Error('blocked')}})")
    click('#trialBtn')
    btn('Start timed trial').click()
    assert 'tab storage' in q('#trialError').inner_text()
    assert js('brief()')==baseline
    assert not errors,errors
    p.context.close()
    print('PASS',width,'px',url.split(':')[0], 'trials, isolation, recovery, versions, storage and downloads',flush=True)

if __name__=='__main__':
    with serve() as url,sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None)
        for w in [320,390,768,1280]:
            verify(browser,url,w)
        verify(browser,(Path(__file__).resolve().parents[1]/'public'/'index.html').as_uri(),1280)
        browser.close()
