"""Targeted checks for scope correction, reply evidence and browser persistence."""
import os
from playwright.sync_api import sync_playwright
from local_site import serve

with serve() as url, sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None)
    for width in [320, 390, 768, 1280]:
        p = browser.new_page(viewport={'width': width, 'height': 725})
        errors = []
        p.on('pageerror', lambda exc: errors.append(str(exc)))
        p.set_default_timeout(5000)
        p.goto(url)
        loc, click = p.locator, p.click

        def press(label):
            p.get_by_role('button', name=label, exact=True).click()

        def check():
            click('#scopeCheck')
            assert loc('#modal').is_visible()
            assert loc('#modal').evaluate('e=>e.scrollWidth<=e.clientWidth+1')

        loc('#request').fill('Build a website.')
        click('#requestForm .primary')
        check()
        assert loc('.scopeCard').count() == 0
        p.keyboard.press('Escape')
        click('#analyse')
        loc('#content textarea').fill('No login. No online payments. Budget ₹15,000.')
        press('Review changes')
        press('Apply changes')
        p.reload()
        check()
        card = loc('.scopeCard').filter(has_text='No online payments')
        assert 'Client reply · No online payments' == card.locator('p').inner_text()
        card.locator('button').click()
        assert loc('.located select').evaluate('e=>document.activeElement===e')
        assert 'No online payments' in loc('.evidenceLine').inner_text()
        assert '15,000' not in loc('.evidenceLine').inner_text()
        assert loc('#quotation mark').count() == 0
        loc('.located select').select_option('task')
        assert '1 excluded' in loc('#scopeCounts').inner_text()
        click('#undo')
        check()
        assert loc('.scopeCard').count() == 2
        click('#close')
        click('#reset')
        press('Continue')
        loc('#request').fill('Edit a reel. Add captions. No captions.')
        click('#requestForm .primary')
        loc('.amber .finding textarea').first.fill('Client mentioned two different options')
        click('[data-view="questions"]')
        press_first = p.get_by_role('button',name='Answer',exact=True).first
        press_first.click()
        loc('.answer').fill('Captions excluded')
        loc('select[aria-label="Save answer as"]').select_option('out')
        press('Save answer')
        assert loc('.conflict').count() == 0
        check()
        assert 'Recorded answer · Captions excluded' in loc('#modal').inner_text()
        click('#close')
        p.evaluate("""localStorage.setItem(prefix+'future',JSON.stringify({time:1e25,name:'future',draft:state}));
          state.items[0].choice={};localStorage.setItem(prefix+'invalid',JSON.stringify({time:1,name:'invalid',draft:state}))""")
        click('#versions')
        assert 'skipped · 2' in loc('#content').inner_text()
        assert not errors, errors
        p.context.close()
        print('PASS reply evidence, decisions and invalid saves at',width,'px')
    browser.close()
