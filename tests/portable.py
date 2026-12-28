"""Open the exact portable HTML and recheck all five examples after refresh."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,sys
file=Path(sys.argv[1] if len(sys.argv)>1 else 'public/index.html').resolve()
with sync_playwright() as s:
    b=s.chromium.launch(executable_path=os.getenv('CHROMIUM') or None)
    for w in (360,1280):
        p=b.new_page(viewport={'width':w,'height':840})
        p.set_default_timeout(6000)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.on('request',lambda req: errors.append('unexpected network request') if req.url.startswith(('http://','https://')) else None)
        for k in range(5):
            p.goto(file.as_uri())
            p.click('[data-demo="'+str(k)+'"]')
            original=p.input_value('#request')
            p.click('#requestForm .primary')
            p.locator('#workspace').wait_for()
            p.reload()
            assert p.locator('#quotation').inner_text()==original,(w,k,'request after refresh')
            p.click('#preview')
            with p.expect_download() as download:
                p.get_by_role('button',name='Download .txt',exact=True).click()
            data=download.value.path().read_text(encoding='utf8')
            assert original in data and data==p.locator('.preview').input_value()
            p.click('#close')
            p.click('#reset')
            p.get_by_role('button',name='Continue',exact=True).click()
            assert not p.input_value('#request')
        assert not errors,errors
        print('PASS 5 offline example journeys including refresh and text download at',w,'px',flush=True)
        p.context.close()
    b.close()
