"""Dedicated actual motion export and render timing; no personal media."""
from pathlib import Path
from statistics import median
import subprocess, json, tempfile
from playwright.sync_api import sync_playwright
OUT=Path("docs/creator-screens")
OUT.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    src=Path(tmp)/"motion.webm"
    subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i","testsrc2=size=320x180:rate=30:duration=3","-f","lavfi","-i","sine=frequency=440:sample_rate=48000:duration=3","-c:v","libvpx","-deadline","realtime","-c:a","libopus","-shortest",str(src)],check=True)
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True,args=["--autoplay-policy=no-user-gesture-required"])
        page=browser.new_page(viewport={"width":1280,"height":800},accept_downloads=True)
        errors=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.goto(Path("index.html").resolve().as_uri())
        page.locator("#startOverlay").wait_for(state="visible")
        page.locator("#file").set_input_files(str(src))
        page.wait_for_function("Object.values(media).some(m=>m.type==='video')")
        page.evaluate("""() => {addMedia(Object.values(media).find(m=>m.type==='video').id);S.ratio="16:9";resize();seek(0);closeLibrary();closeProps();}""")
        page.wait_for_function("els[S.clips[0].id]?.el.readyState>=2")
        timings=page.evaluate("""() => {
          const g=document.createElement("canvas").getContext("2d");g.canvas.width=1280;g.canvas.height=720;
          const c={grade:{...GRADE_DEFAULT,exposure:.3,saturation:.75}},lut=gradeTable(c);
          const reset=()=>{const grad=g.createLinearGradient(0,0,1280,720);grad.addColorStop(0,"#1362a7");grad.addColorStop(1,"#e8ad39");g.fillStyle=grad;g.fillRect(0,0,1280,720);};
          const original=()=>{const im=g.getImageData(0,0,1280,720),d=im.data,t=[0,0,0];for(let i=0;i<d.length;i+=4){cubeSample(lut,d[i]/255,d[i+1]/255,d[i+2]/255,t);d[i]=255*t[0];d[i+1]=255*t[1];d[i+2]=255*t[2];}g.putImageData(im,0,0);};
          const measure=fn=>{const a=[];for(let i=0;i<9;i++){reset();const s=performance.now();fn();g.getImageData(0,0,1,1);if(i)a.push(performance.now()-s);}return a;};
          return {old:measure(original),cpu:measure(()=>applyGradeCPU(lut,g,1280,720)),auto:measure(()=>applyGrade(c,g,1280,720)),gpu:!!postGPU};
        }""")
        print("Grade timing ms (median):", {k:median(v) if isinstance(v,list) else v for k,v in timings.items()},flush=True)
        page.locator("#exportBtn").click()
        page.locator("#deliverMode").select_option("video")
        page.locator("#deliverSize").select_option("360")
        page.locator("#deliverFps").select_option("30")
        with page.expect_download(timeout=60000) as dl:
            page.locator("#deliverGo").click()
        out=OUT/("motion-export"+Path(dl.value.suggested_filename).suffix)
        dl.value.save_as(str(out))
        probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-show_frames","-select_streams","v:0","-of","json",str(out)]))
        stamps=[float(f["best_effort_timestamp_time"]) for f in probe["frames"] if "best_effort_timestamp_time" in f]
        gaps=[b-a for a,b in zip(stamps,stamps[1:]) if b>a]
        streams=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-of","json",str(out)]))["streams"]
        report=page.evaluate("lastRenderReport")
        summary={"render":report,"encoded_frames":len(stamps),"median_gap_ms":round(median(gaps)*1000,2),"max_gap_ms":round(max(gaps)*1000,2),"gaps_over_67ms":sum(g>.067 for g in gaps),"streams":[s["codec_type"]+":"+s.get("codec_name","") for s in streams],"grade_ms":{k:round(median(v),2) if isinstance(v,list) else v for k,v in timings.items()}}
        (OUT/"render-report.json").write_text(json.dumps(summary,indent=2))
        print("Motion export:",json.dumps(summary),flush=True)
        assert any(s["codec_type"]=="audio" for s in streams),"Audio stream missing"
        assert len(stamps)>=60 and 2.5<=stamps[-1]-stamps[0]<=3.5,summary
        # Validate motion is actually present, not merely repeated image timestamps.
        hashes=subprocess.check_output(["ffmpeg","-v","error","-i",str(out),"-map","0:v:0","-f","framemd5","-"],text=True)
        frames=[x.rsplit(",",1)[-1].strip() for x in hashes.splitlines() if not x.startswith("#") and "," in x]
        assert len(set(frames))>=45, "Motion lost or frozen frames"
        assert not errors,errors
        browser.close()
