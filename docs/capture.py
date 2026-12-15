from pathlib import Path
from playwright.sync_api import sync_playwright

OUT=Path("docs/screenshots")
OUT.mkdir(parents=True,exist_ok=True)
URL=Path("index.html").resolve().as_uri()

with sync_playwright() as p:
    browser=p.chromium.launch(headless=True,args=["--autoplay-policy=no-user-gesture-required"])
    page=browser.new_page(viewport={"width":1440,"height":960},device_scale_factor=1,locale="fr-FR")
    errors=[]
    page.on("pageerror",lambda e: errors.append(str(e)))
    page.goto(URL)
    page.locator("#testBtn").click()
    page.locator("#demoBtn").click()
    page.locator("#testDialog").wait_for(state="hidden",timeout=30000)
    page.locator("#trV .item").first.wait_for()
    def clip():
        page.locator("#trV .item").first.click(position={"x":30,"y":20})
        page.evaluate("seek(1.3)")
    def tab(key):
        page.locator('#tabs [data-t="'+key+'"]').click()
    def capture(name):
        page.wait_for_timeout(500)
        page.screenshot(path=str(OUT/name),animations="disabled")
        print("Captured",name,flush=True)
    clip()
    tab("media")
    capture("01-montage.png")
    tab("fx")
    page.get_by_role("button",name="Pellicule 35 mm").click()
    page.locator("#tabBody").evaluate("(e)=>e.scrollTop=e.scrollHeight")
    capture("02-effets.png")
    tab("grade")
    page.locator("#gradeLook").select_option(label="Film print chaud")
    capture("03-couleur.png")
    page.locator("#trA .item").first.click(position={"x":30,"y":20})
    tab("mix")
    page.locator("#mixPreset").select_option(label="Voix claire")
    capture("04-mixage.png")
    page.locator("#exportBtn").click()
    page.locator("#deliverDialog").wait_for(state="visible")
    page.locator("#deliverSize").select_option("1080")
    capture("05-export.png")
    page.locator("#deliverClose").click()
    page.set_viewport_size({"width":430,"height":932})
    page.evaluate("closeProps(); seek(1.3)")
    tab("media")
    capture("06-mobile.png")
    if errors:
        raise RuntimeError("JS page errors: "+" | ".join(errors[:10]))
    browser.close()
