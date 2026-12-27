"""Run isolated UI checks on the trial forms. Synthetic entries never leave the test profile."""
import json
import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from playwright.sync_api import sync_playwright


def check(browser, url, width):
    page = browser.new_page(viewport={"width": width, "height": 850})
    page.set_default_timeout(5500)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    loc = page.locator

    def open_page(path):
        assert page.goto(url + path).ok
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")

    def download(selector):
        with page.expect_download() as result:
            loc(selector).click()
        return json.loads(result.value.path().read_text(encoding="utf-8"))

    open_page("/trial/")
    assert "₹15,000" in loc("#message").inner_text()
    assert loc('a[href="/observer/"]').count() == 0
    assert loc('a[href="/"]').is_visible()
    open_page("/observer/")
    assert "0 of 5" in loc("#total").inner_text()
    assert loc("#share").get_attribute("href") == "/trial/"
    assert loc('a[href="/review/"]').is_visible()
    loc("#people summary").first.click()
    loc("#P1begin").click()
    assert loc("#P1begin").is_disabled()
    page.reload()
    loc("#people summary").first.click()
    loc("#P1end").click()
    assert loc("#P1end").is_disabled()
    for k, v in dict(file="TXT", help="No", stopped="No", scope="Yes", budget="Yes", pay="Yes", login="Yes").items():
        loc("#P1" + k).select_option(v)
    assert "1 unaided" in loc("#total").inner_text()
    loc("#P1login").select_option("No")
    assert "1 missed" in loc("#total").inner_text()
    result = download("#save")
    assert not result["results"][0]["unaided"] and result["results"][0]["missed"] == 1
    assert result["build"] == result["results"][0]["revision"] != "__REVISION__"
    loc("#P1file").select_option("No file")
    assert download("#save2")["results"][0]["missed"] is None

    open_page("/review/")
    loc("#next").click()
    assert loc("#step2").is_hidden() and loc("#hint").inner_text()
    for code in "ABCDE":
        loc("#" + code + "reading").fill("Synthetic QA " + code)
    loc("#next").click()
    page.reload()
    assert loc("#step2").is_visible()
    assert loc("#Areading").get_attribute("readonly") is not None
    loc("#download").click()
    assert loc("#result").inner_text()
    for code in "ABCDE":
        loc("#" + code + "actual").fill("Synthetic QA " + code)
        loc("#" + code + "quotes").select_option("Yes")
        loc("#" + code + "agreement").select_option("Uncertain")
    reviewed = download("#download")
    assert len(reviewed["rows"]) == 5 and reviewed["build"] == result["build"]
    assert not errors, errors
    page.context.close()
    print("PASS trial forms", width, flush=True)


if __name__ == "__main__":
    handler = partial(SimpleHTTPRequestHandler, directory="public")
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as httpd, sync_playwright() as pw:
        Thread(target=httpd.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"))
        for width in (1280, 390, 320):
            check(browser, "http://127.0.0.1:" + str(httpd.server_port), width)
        browser.close()
        httpd.shutdown()
