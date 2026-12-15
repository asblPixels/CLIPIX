from pathlib import Path
from playwright.sync_api import sync_playwright
OUT=Path("docs/creator-screens")
OUT.mkdir(parents=True,exist_ok=True)
URL=Path("index.html").resolve().as_uri()
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,args=["--autoplay-policy=no-user-gesture-required"])
    page=browser.new_page(viewport={"width":1440,"height":960},device_scale_factor=1,locale="fr-FR",accept_downloads=True)
    errors=[]
    page.on("pageerror",lambda e: errors.append(str(e)))
    page.goto(URL)
    page.locator("#startOverlay").wait_for(state="visible")
    page.screenshot(path=str(OUT/"01-start.png"))
    page.locator("#startDemo").click()
    page.locator("#startOverlay").wait_for(state="hidden",timeout=30000)
    page.locator("#testDialog").wait_for(state="hidden")
    assert page.locator("#trV .item").count()==2
    assert page.evaluate("S.audios[0].at")==0
    def select_clip():
        page.locator("#trV .item").first.click(position={"x":30,"y":20})
        page.evaluate("seek(1.3)")
    def tab(k):
        page.locator('#tabs [data-t="'+k+'"]').click()
    def capture(name):
        page.wait_for_timeout(250)
        page.screenshot(path=str(OUT/name),animations="disabled")
    select_clip()
    tab("media")
    page.locator("#mediaSearch").fill("SCÈNE 01")
    assert page.locator("#mediaGrid .media").count()==1
    page.locator("#mediaSearch").fill("")
    capture("02-editor.png")
    page.locator("#quickProps [data-quick=fit]").click()
    assert page.evaluate("findSel().fit")=="cover"
    page.locator("#advancedBtn").click()
    assert page.locator("[data-k=rotation]").is_visible()
    page.locator("#advancedBtn").click()
    tab("filter")
    page.locator("[data-f='Golden Hour']").click()
    assert page.evaluate("findSel().filter")=="Golden Hour"
    capture("03-filters.png")
    page.locator("#compareBtn").click()
    assert page.evaluate("compareBefore")
    page.locator("#compareBtn").click()
    tab("fx")
    page.get_by_role("button",name="Pellicule 35 mm").click()
    assert page.evaluate("findSel().fx.length")==4
    capture("04-effects.png")
    tab("grade")
    page.locator("#gradeLook").select_option(label="Film print chaud")
    capture("05-color.png")
    page.locator("#trA .item").first.click(position={"x":30,"y":20})
    tab("mix")
    page.locator("#mixPreset").select_option(label="Voix claire")
    capture("06-audio.png")
    page.locator("#exportBtn").click()
    page.locator("[data-deliver-preset=social]").click()
    assert page.locator("#deliverSize").input_value()=="1080"
    capture("07-export.png")
    page.locator("[data-deliver-preset=sound]").click()
    assert page.locator("#deliverMode").input_value()=="wav"
    with page.expect_download(timeout=60000) as wav:
        page.locator("#deliverGo").click()
    assert wav.value.suggested_filename.endswith(".wav")
    wav.value.save_as("/tmp/clipix-check.wav")
    assert Path("/tmp/clipix-check.wav").read_bytes()[:4]==b"RIFF"
    page.locator("#modal").wait_for(state="hidden")
    page.set_viewport_size({"width":430,"height":932})
    page.evaluate("closeProps(); seek(1.3)")
    tab("media")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    capture("08-mobile.png")
    if errors: raise RuntimeError("JS page errors: "+" | ".join(errors[:10]))
    browser.close()
    print("Creator Studio UI, filter/FX/grade/audio and WAV browser checks passed.")
