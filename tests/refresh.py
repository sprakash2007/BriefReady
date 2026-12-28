"""Repeat immediate refresh after an invalid paste and a corrected request."""
import os
from playwright.sync_api import sync_playwright
from local_site import serve

with serve() as url, sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM") or None)
    for width in [320,390,768,1024,1366]:
        page = browser.new_page(viewport=dict(width=width,height=900))
        page.goto(url)
        page.set_default_timeout(6000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        for n in range(20):
            value = f"Build a one-page bakery website. No payments. No login. Budget ₹15,000. Request {n+1}."
            page.fill('#request','a'*5001)
            page.click('#requestForm .primary')
            assert '5,000' in page.inner_text('#error')
            page.fill('#request',value)
            page.reload()
            assert page.locator('#request').input_value()==value, (n,width)
            assert not errors, errors
        print('PASS 20 corrected requests with immediate refresh at',width,'px',flush=True)
        page.context.close()
    browser.close()
