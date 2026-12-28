"""Exercise the actual Streamlit iframe against an isolated browser profile."""
import os
from pathlib import Path
from contextlib import nullcontext
from local_site import serve
from playwright.sync_api import sync_playwright

URL = os.getenv("BRIEFREADY_URL", "http://127.0.0.1:8501")
SHOTS = os.getenv("BRIEFREADY_SHOTS")
REQUEST = "Build a one-page bakery website. Add a cake enquiry form. No online payments. No login. Budget ₹15,000."


def journey(browser, width):
    errors = []
    page = browser.new_page(viewport={"width": width, "height": 960})
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.set_default_timeout(9000)
    page.goto(URL)
    app = page if os.getenv("BRIEFREADY_STATIC") else page.frame_locator("iframe").first
    loc = app.locator

    def js(expr):
        return loc("body").evaluate("() => " + expr)

    def click(selector):
        loc(selector).click()

    def btn(label):
        return app.get_by_role("button", name=label, exact=True)

    def check_width():
        assert js("document.documentElement.scrollWidth<=innerWidth+1"), width

    def shot(tag):
        check_width()
        if SHOTS and width == 1280:
            page.screenshot(path=str(Path(SHOTS) / (tag + ".png")))

    def save(label):
        click("#saveApproval")
        loc(".versionField").fill(label)
        loc("#content select").select_option("approved")
        btn("Save approved version").click()

    def reply(message):
        click("#analyse")
        loc("#content textarea").fill(message)
        btn("Review changes").click()

    def reset():
        click("#reset")
        btn("Continue").click()
        loc("#request").wait_for()

    def generate():
        click("#requestForm .primary")
        loc("#workspace").wait_for()
        check_width()

    def download(button):
        with page.expect_download() as handle:
            button.click()
        return handle.value.path().read_text(encoding="utf-8")

    loc("#request").wait_for()
    shot("start")
    click("#versions")
    assert "Generate a brief" in loc("#content").inner_text()
    click("#close")
    click("#checks")
    assert "140 of 140 passed" in loc("#content").inner_text()
    click("#close")
    for invalid in ["", "  ", "!!!", "123", "a" * 5001]:
        loc("#request").fill(invalid)
        click("#requestForm .primary")
        assert loc("#error").inner_text()
    assert "won’t be saved" in loc("#recovery").inner_text()
    loc("#request").fill(REQUEST)
    page.reload()
    loc("#request").wait_for()
    assert loc("#request").input_value() == REQUEST, js("[input.value.length, input.value.slice(0,60), sessionStorage.getItem(draftKey)?.slice(0,140)]")
    generate()
    assert js("tasks().length===2 && state.items.filter(i=>i.kind==='out').length===2")
    save("  ")
    assert "Enter a version name" in loc("#content .error").inner_text()
    click("#close")
    save("Enquiry")
    save(" enquiry ")
    assert "already saved" in loc("#content .error").inner_text()
    click("#close")
    reply("Reserve the slot immediately. Budget ₹25,000.")
    assert not loc(".proposal.warning input").first.is_checked()
    btn("Apply changes").click()
    assert js("tasks().some(i=>i.text.includes('reservation form')) && !tasks().some(i=>i.text.includes('enquiry'))")
    assert js("state.items.some(i=>i.text.includes('15,000'))")
    reply("Reserve the slot immediately. Budget ₹25,000.")
    assert "Reply already saved" in loc("#modalTitle").inner_text()
    btn("Done").click()
    assert js("state.messages.length===1")
    save("Reservation")
    page.reload()
    loc("#workspace").wait_for()
    assert js("state.messages.length===1")
    click("#versions")
    btn("Compare versions").click()
    shot("compare")
    log = download(btn("Download change log (.md)"))
    assert "enquiry form" in log and "reservation form" in log
    assert "15,000" in log and "25,000" not in log.split("## Reply history")[0]
    click("#close")
    click("#versions")
    btn("Reopen").last.click()
    btn("Continue").click()
    assert js("!state.messages && state.items.some(i=>i.text.includes('15,000')) && tasks().some(i=>i.text.includes('enquiry'))")
    assert js("loadVersions().rows.length===2")
    reset()
    click('[data-demo="4"]')
    generate()
    shot("reel")
    assert js("questions().length === 4")
    assert js("state.items.every(i=>state.source.slice(i.start,i.start+i.quote.length)===i.quote)")
    assert js("state.items.some(i=>i.key==='captions'&&i.kind==='unclear') && !tasks().some(i=>/caption/i.test(i.text))")
    assert js("state.items.some(i=>i.key==='footage'&&i.kind==='fact') && state.items.some(i=>i.key==='music'&&i.kind==='out')")
    click("#analyse")
    btn("Try a sample reply").click()
    btn("Review changes").click()
    assert not loc(".proposal.warning input").is_checked()
    loc(".proposal.warning input").check()
    btn("Apply changes").click()
    assert js("tasks().some(i=>i.key==='captions') && state.items.some(i=>i.key==='runtime'&&i.text.includes('30'))")
    save("Reel")
    click("#versions")
    loc("#content select").first.select_option(label="Enquiry")
    btn("Compare versions").click()
    assert "enquiry form" in loc(".minus").first.inner_text() and "captions" in loc(".plus").first.inner_text()
    click("#close")
    reset()
    click('[data-demo="3"]')
    generate()
    assert js("tasks().length===2 && questions().length===6")
    click("#analyse")
    btn("Try a sample reply").click()
    btn("Review changes").click()
    shot("fest")
    btn("Apply changes").click()
    assert js("tasks().length===3 && questions().length===4 && state.items.some(i=>i.text.includes('15,000'))")
    click("#undo")
    assert js("tasks().length===2")
    click("#analyse")
    btn("Try a sample reply").click()
    btn("Review changes").click()
    btn("Apply changes").click()
    click('[data-view="tasks"]')
    loc("#panel input").first.check()
    page.reload()
    loc("#progress").wait_for()
    assert loc("#panel input").first.is_checked()
    assert btn("Preview & export").is_visible()
    click("#preview")
    for ext in ["txt", "md"]:
        if ext == "md":
            btn("Markdown").click()
        text = loc("#content textarea").input_value()
        assert download(btn("Download ." + ext)) == text
        assert "15,000" in text
    click("#close")
    js("localStorage.setItem(prefix+'broken','{')")
    click("#versions")
    assert "skipped" in loc("#content").inner_text()
    click("#close")
    js("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
    js("Object.defineProperty(window,'sessionStorage',{get(){throw Error('blocked')}})")
    save("Blocked")
    assert "Could not save" in loc("#content").inner_text()
    assert "unavailable" in loc("#recovery").inner_text()
    click("#close")
    click("#preview")
    assert download(btn("Download .txt"))
    assert not errors, errors
    print("PASS", width, "px", flush=True)
    page.context.close()


if __name__ == "__main__":
    local = os.getenv('BRIEFREADY_STATIC') and not os.getenv('BRIEFREADY_URL')
    with (serve() if local else nullcontext(URL)) as address, sync_playwright() as pw:
        URL = address
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        print("Chromium", browser.version)
        for width in map(int, os.getenv("WIDTHS", "1280,1024,768,430,390,320").split(",")):
            journey(browser, width)
        browser.close()
