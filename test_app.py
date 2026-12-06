"""Run responsive UI checks and exercise the generated ServiceNow iframe."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
from xml.etree import ElementTree

root = Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM") or None, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 390, "height": 844})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto((root / "index.html").as_uri())
    assert "Retard de 15 min" in page.locator("#plans").inner_text()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.fill("#closing", "2026-12-07T11:00")
    assert "Marge de 0 min" in page.locator("#plans").inner_text()
    page.click("#save")
    page.click("#reset")
    page.click("#load")
    assert page.input_value("#closing") == "2026-12-07T11:00"
    page.click("#add")
    assert page.locator("details").count() == 4
    page.locator("details").last.get_by_role("button").click()
    assert page.locator("details").count() == 3
    page.fill("#closing", "2026-12-07T09:00")
    assert page.locator("#plans .plan").count() == 0
    page.click("#reset")
    assert page.evaluate("""() => evaluateRoute({opening:'2026-12-08T00:00',closing:'2026-12-08T01:00',duration:30},
        {prior:'2026-12-07T23:50',travel:30,buffer:0,name:'Nuit'}).margin""") == 10
    frame_html = ElementTree.parse(root / "servicenow-page.xml").getroot().find("iframe")
    page.set_content(ElementTree.tostring(frame_html, encoding="unicode", method="html"))
    page.evaluate("window.GlideModal={get:()=>({getPreference:()=>'WOT-TEST'})}")
    page.add_script_tag(path=str(root / "servicenow-client.js"))
    pane = page.frame_locator("#fsm_relais_frame")
    pane.get_by_text("Work Order Task · WOT-TEST").wait_for()
    assert pane.locator("#opening").input_value() == ""
    assert not errors, errors
    browser.close()
    print("Verified mobile layout, simulations, persistence, team editing, invalid and overnight windows, and ServiceNow iframe with a mock task.")
