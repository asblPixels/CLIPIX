"""Acceptance for the bundled deterministic renderer, using a moving video plus audio."""
from pathlib import Path
import tempfile, subprocess, json, statistics, os
from playwright.sync_api import sync_playwright
OUT=Path("docs/creator-screens")
OUT.mkdir(parents=True,exist_ok=True)
URL=Path(os.environ.get("CLIPIX_BUNDLE","dist/index.html")).resolve().as_uri()
with tempfile.TemporaryDirectory() as tmp:
    src=Path(tmp)/"source.webm"
    subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i","testsrc2=size=320x180:rate=30:duration=2","-f","lavfi","-i","sine=frequency=440:sample_rate=48000:duration=2","-c:v","libvpx","-deadline","realtime","-c:a","libopus","-shortest",str(src)],check=True)
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True,args=["--autoplay-policy=no-user-gesture-required"])
        page=browser.new_page(viewport={"width":1280,"height":800},accept_downloads=True)
        errors=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.on("console",lambda m: print("console",m.text,flush=True) if m.type=="error" else None)
        page.goto(URL)
        page.wait_for_function("!!window.ClipixMedia && typeof VideoEncoder==='function'")
        page.locator("#file").set_input_files(str(src))
        page.wait_for_function("Object.values(media).some(m=>m.type==='video')")
        page.evaluate("""() => {addMedia(Object.values(media).find(m=>m.type==='video').id);S.ratio="16:9";resize();const c=S.clips[0];c.out=2;c.videoFadeIn=.2;c.videoFadeOut=.2;seek(0);closeLibrary();closeProps();renderAll();}""")
        page.locator("#exportBtn").click()
        page.locator("#deliverMode").select_option("video")
        page.locator("#deliverEngine").select_option("offline")
        page.locator("#deliverSize").select_option("360")
        page.locator("#deliverFps").select_option("30")
        assert page.locator("#deliverGo").is_enabled()
        page.screenshot(path=str(OUT/"21-precise-export.png"))
        try:
            with page.expect_download(timeout=120000) as dl:
                page.locator("#deliverGo").click()
                page.wait_for_function("!exporting",timeout=115000)
                assert page.evaluate("lastRenderReport?.mode==='offline'"),page.locator("#toast").inner_text()
            out=OUT/"precise-export.webm"
            dl.value.save_as(str(out))
        except Exception:
            print("Export status",page.locator("#toast").inner_text(),page.locator("#mtxt").inner_text(),page.evaluate("lastRenderReport"),errors,flush=True)
            raise
        report=page.evaluate("lastRenderReport")
        stamps=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_frames","-select_streams","v:0","-show_entries","frame=best_effort_timestamp_time","-of","json",str(out)]))["frames"]
        timestamps=[float(f["best_effort_timestamp_time"]) for f in stamps]
        gaps=[b-a for a,b in zip(timestamps,timestamps[1:])]
        streams=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(out)]))["streams"]
        hashes=subprocess.check_output(["ffmpeg","-v","error","-i",str(out),"-map","0:v:0","-f","framemd5","-"],text=True)
        unique=len(set(x.rsplit(",",1)[-1].strip() for x in hashes.splitlines() if not x.startswith("#") and "," in x))
        summary={"render":report,"encoded_frames":len(timestamps),"max_gap_ms":round(max(gaps)*1000,2),"median_gap_ms":round(statistics.median(gaps)*1000,2),"unique_frames":unique,"streams":[s["codec_type"]+":"+s.get("codec_name","") for s in streams]}
        print("Precise export:",json.dumps(summary),flush=True)
        (OUT/"precise-report.json").write_text(json.dumps(summary,indent=2))
        assert report["frames"]==60 and report["missed"]==0 and len(timestamps)==60,summary
        assert max(gaps)<.035 and min(gaps)>.031,summary
        assert unique>=50,summary
        assert any(s["codec_type"]=="audio" for s in streams),summary
        assert report["nativeComposition"] and report["renderWidth"]==640 and report["renderHeight"]==360,report
        assert page.evaluate("cv.width===1280 && cv.height===720")
        # Exercise 1080p60 with MP4 where the browser exposes both encoders.
        supported=page.evaluate("""async () => !!(await ClipixMedia.getFirstEncodableVideoCodec(["avc"],{width:1920,height:1080})) && !!(await ClipixMedia.getFirstEncodableAudioCodec(["aac"],{numberOfChannels:2,sampleRate:48000}))""")
        page.locator("#shareClose").click()
        page.locator("#exportBtn").click()
        page.locator("#deliverEngine").select_option("offline")
        page.locator("#deliverSize").select_option("1080")
        page.locator("#deliverFps").select_option("60")
        page.locator("#deliverCodec").select_option("video/mp4" if supported else "video/webm")
        with page.expect_download(timeout=180000) as hd:
            page.locator("#deliverGo").click()
        hdout=OUT/("precise-hd.mp4" if supported else "precise-hd.webm")
        hd.value.save_as(str(hdout))
        page.wait_for_function("!exporting",timeout=180000)
        hdreport=page.evaluate("lastRenderReport")
        info=json.loads(subprocess.check_output(["ffprobe","-v","error","-count_frames","-show_streams","-of","json",str(hdout)]))["streams"]
        v=next(s for s in info if s["codec_type"]=="video")
        a=next(s for s in info if s["codec_type"]=="audio")
        assert (v["width"],v["height"],int(v["nb_read_frames"]))==(1920,1080,120),v
        assert hdreport["nativeComposition"] and hdreport["missed"]==0,hdreport
        if supported: assert v["codec_name"]=="h264" and a["codec_name"]=="aac",info
        (OUT/"precise-hd-report.json").write_text(json.dumps({"mp4_supported":supported,"render":hdreport,"streams":info},indent=2))
        print("HD60 export:",hdreport,"MP4 supported:",supported,flush=True)
        assert not errors,errors
        browser.close()
