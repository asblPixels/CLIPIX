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
    assert page.locator("#tabs button").count()==6
    assert not page.locator("#lib").is_visible()
    assert not page.locator("#inspector").is_visible()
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
        direct=page.locator('#tabs [data-t="'+k+'"]')
        if direct.count():
            if not page.evaluate("(k)=>tab===k&&document.body.classList.contains('libraryOpen')",k):
                direct.click()
        else:
            page.locator("#moreTools").click()
            page.locator('[data-tool="'+k+'"]').click()
        assert page.locator("#lib").is_visible()
        assert not page.locator("#inspector").is_visible()
    def inspector():
        if not page.locator("#inspector").is_visible():
            page.locator("#editBtn").click()
        assert page.locator("#inspector").is_visible()
        assert not page.locator("#lib").is_visible()
    def preview_option(id):
        page.locator("#previewMenu").click()
        page.locator("#"+id).click()
    def capture(name):
        page.wait_for_timeout(250)
        page.screenshot(path=str(OUT/name),animations="disabled")
    select_clip()
    tab("media")
    page.locator("#mediaSearch").fill("SCÈNE 01")
    assert page.locator("#mediaGrid .media").count()==1
    page.locator("#mediaSearch").fill("")
    capture("02-editor.png")
    inspector()
    page.locator("#quickProps [data-quick=fit]").click()
    assert page.evaluate("findSel().fit")=="cover"
    page.locator("#advancedBtn").click()
    assert page.locator("[data-k=rotation]").is_visible()
    page.locator("#advancedBtn").click()
    tab("filter")
    page.locator("[data-f='Golden Hour']").click()
    assert page.evaluate("findSel().filter")=="Golden Hour"
    capture("03-filters.png")
    page.locator("#visualApply").click()
    assert page.evaluate("!visualDraft&&findSel().filter==='Golden Hour'")
    preview_option("optionCompare")
    assert page.evaluate("compareBefore")
    preview_option("optionCompare")
    tab("fx")
    page.get_by_role("button",name="Pellicule 35 mm").click()
    assert page.evaluate("findSel().fx.length")==4
    capture("04-effects.png")
    page.locator("#visualApply").click()
    assert page.evaluate("!visualDraft&&findSel().fx.length===4")
    tab("grade")
    page.locator("#gradeLook").select_option(label="Film print chaud")
    capture("05-color.png")
    page.locator("#visualApply").click()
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
    # Pointer-driven trim, fades, copy/paste and duplicate; undo preserves original.
    page.evaluate("closeLibrary();closeProps();sel={kind:'v',id:S.clips[0].id};renderAll();seek(0)")
    clip=page.locator("#trV .item").first
    initial=page.evaluate("findSel().out")
    handle=clip.locator(".h.r").bounding_box()
    page.mouse.move(handle["x"]+handle["width"]/2,handle["y"]+handle["height"]/2)
    page.mouse.down()
    page.mouse.move(handle["x"]+handle["width"]/2-30,handle["y"]+handle["height"]/2,steps=6)
    page.mouse.up()
    assert page.evaluate("findSel().out")<initial-.4,(initial,page.evaluate("findSel().out"))
    handle=clip.locator(".h.r").bounding_box()
    page.mouse.move(handle["x"]+handle["width"]/2,handle["y"]+handle["height"]/2)
    page.mouse.down()
    page.mouse.move(handle["x"]+handle["width"]/2+30,handle["y"]+handle["height"]/2,steps=6)
    page.mouse.up()
    assert abs(page.evaluate("findSel().out")-initial)<.05
    for side,dx in [("in",48),("out",-48)]:
        grip=clip.locator('[data-fade="'+side+'"]').bounding_box()
        page.mouse.move(grip["x"]+grip["width"]/2,grip["y"]+grip["height"]/2)
        page.mouse.down()
        page.mouse.move(grip["x"]+grip["width"]/2+dx,grip["y"]+grip["height"]/2,steps=8)
        page.mouse.up()
    assert page.evaluate("findSel().videoFadeIn>.7&&findSel().videoFadeOut>.7")
    capture("20-fade-handles.png")
    page.evaluate("""() => {const c=findSel();if(Math.abs(clipFadeAlpha(c,c.videoFadeIn/2)-.5)>.01)throw Error("Fade curve");const texts=S.texts;S.texts=[];seek(0);draw();const p=ctx.getImageData(cv.width/2,cv.height/2,1,1).data;S.texts=texts;if(p[0]+p[1]+p[2]>3)throw Error("Intro not black");}""")
    page.locator("#timelineMenu").click()
    page.locator("#optionCopy").click()
    page.evaluate("seek(totalDur())")
    page.locator("#timelineMenu").click()
    page.locator("#optionPaste").click()
    assert page.evaluate("S.clips.length===3&&findSel().videoFadeIn>.7")
    page.locator("#timelineMenu").click()
    page.locator("#optionDuplicate").click()
    assert page.evaluate("S.clips.length===4")
    page.evaluate("undo();undo();sel={kind:'v',id:S.clips[0].id};renderAll();seek(0)")
    assert page.evaluate("S.clips.length===2")
    page.evaluate("""async () => {const a=await projectArchive();const p=await readProject(a);if(p.state.clips[0].videoFadeIn<.7||p.state.clips[0].videoFadeOut<.7)throw Error("Lost fades");for(const m of p.bank.values())URL.revokeObjectURL(m.url);}""")
    page.evaluate("S.clips[0].videoFadeIn=0;S.clips[0].videoFadeOut=0;renderAll()")
    # Verify accelerated color and keying against CPU reference (tolerance for RGBA8 LUT).
    result=page.evaluate("""() => {
      const a=document.createElement("canvas"),b=document.createElement("canvas");a.width=b.width=8;a.height=b.height=8;
      const x=a.getContext("2d"),y=b.getContext("2d");x.fillStyle="#a54c20";x.fillRect(0,0,8,4);x.fillStyle="#16b795";x.fillRect(0,4,8,4);y.drawImage(a,0,0);
      const c={grade:{...GRADE_DEFAULT,exposure:.3,saturation:.7}},l=gradeTable(c);applyGradeCPU(l,x,8,8);
      const gpu=gpuPost(c,y,8,8,1,l);if(!gpu)applyGradeCPU(l,y,8,8);
      const u=x.getImageData(0,0,8,8).data,v=y.getImageData(0,0,8,8).data;
      let delta=0;for(let i=0;i<u.length;i++)delta=Math.max(delta,Math.abs(u[i]-v[i]));if(delta>4)throw Error("GPU color mismatch "+delta);
      x.fillStyle="#00ff00";x.fillRect(0,0,8,8);x.fillStyle="#ff0000";x.fillRect(0,0,4,4);y.clearRect(0,0,8,8);y.drawImage(a,0,0);
      applyChromaCPU({},x,8,8);applyChroma({},y,8,8);
      if(y.getImageData(1,1,1,1).data[3]<250||y.getImageData(7,7,1,1).data[3]>5)throw Error("Chroma GPU alpha");
      if(filterCSS(FILTERS.Aucun)!=="none")throw Error("Neutral filter");
      if(frameSchedule(.25,24,2).missed!==3)throw Error("Frame cadence");
      return {gpu,delta};
    }""")
    print("Rendering fidelity:",result)
    # Real compositing and portable project roundtrip.
    page.evaluate("""async () => {
      seek(0.6); setTab("media");
      const image=document.createElement("canvas");image.width=320;image.height=180;
      const g=image.getContext("2d");g.fillStyle="#00ff00";g.fillRect(0,0,320,180);g.fillStyle="#ff0000";g.fillRect(120,50,80,80);
      const b=await new Promise(r=>image.toBlob(r,"image/png"));
      await importFiles([new File([b],"Fond-vert.png",{type:"image/png"})]);
      const m=Object.values(media).find(x=>x.name==="Fond-vert.png");addOverlay(m.id,0.6);const o=findSel();o.zoom=1;o.panX=0;o.panY=0;o.keyEnabled=true;renderAll();seek(1);draw();
      const p=ctx.getImageData(cv.width/2,cv.height/2,1,1).data;
      if(p[0]<240||p[1]>20)throw Error("Chroma foreground lost");
      const q=ctx.getImageData(10,10,1,1).data;
      if(q[1]>220&&q[0]<50)throw Error("Green background remains");
    }""")
    assert page.locator("#trO .item").count()==1
    capture("09-compositing.png")
    page.evaluate("""async () => {const a=await projectArchive(); const p=await readProject(a);if(p.state.overlays.length!==1||p.state.clips.length!==2||p.bank.size!==4||!p.state.overlays[0].keyEnabled)throw Error("Archive state incomplete");for(const m of p.bank.values())URL.revokeObjectURL(m.url);}""")
    page.locator("#projectBtn").click()
    with page.expect_download(timeout=60000) as project:
        page.locator("#projectSave").click()
    assert project.value.suggested_filename.endswith(".clipix")
    project.value.save_as("/tmp/clipix-check.clipix")
    assert Path("/tmp/clipix-check.clipix").read_bytes()[:8]==b"CLIPIX01"
    page.on("dialog", lambda d: d.accept())
    page.evaluate('sel={kind:"o",id:S.overlays[0].id};delSel()')
    assert page.evaluate("S.overlays.length===0")
    page.locator("#projectFile").set_input_files("/tmp/clipix-check.clipix")
    page.wait_for_function('!projectBusy && S.overlays.length===1',timeout=60000)
    page.locator("#modal").wait_for(state="hidden",timeout=60000)
    assert page.evaluate("S.overlays.length===1 && S.overlays[0].keyEnabled && Object.keys(media).length===4")
    # Guidance and keyframe animation.
    tab("guide")
    assert page.locator(".guideStep").count()==5
    capture("15-guide.png")
    preview_option("optionSafe")
    assert page.locator("#safeFrame").is_visible()
    preview_option("optionSafe")
    assert not page.locator("#safeFrame").is_visible()
    select_clip()
    inspector()
    page.locator("#advancedBtn").click()
    page.locator("#keyTime").fill("0")
    page.locator("#keyZoom").fill("1")
    page.locator("#keyAdd").click()
    page.locator("#keyTime").fill("2")
    page.locator("#keyZoom").fill("1.6")
    page.locator("#keyEase").select_option("linear")
    page.locator("#keyAdd").click()
    assert page.evaluate("Math.abs(sampleKeyframes(findSel(),1).zoom-1.3)<.001")
    assert page.locator("#trV .keyMarker").count()==2
    capture("16-keyframes.png")
    page.evaluate("""async () => {const a=await projectArchive();const p=await readProject(a);if(p.state.clips[0].keys.length!==2)throw Error("Lost keyframes");for(const m of p.bank.values())URL.revokeObjectURL(m.url);}""")
    page.locator("#advancedBtn").click()
    # Social creator tools: catalog, actual transition rendering, masks, subtitles and waveforms.
    assert page.locator(".brandMark svg").count()==1
    page.wait_for_function("Object.values(media).some(m=>m.type==='audio'&&m.peaks?.length)",timeout=30000)
    assert page.locator("#trA .waveform").count()>0
    page.evaluate("closeLibrary();closeProps();sel=null;renderAll()")
    page.locator("#trV .joinTransition").first.click()
    assert page.locator("#transitionGroup").is_visible()
    page.locator("#transitionGroup").select_option("Caméra")
    assert page.locator("[data-tr=pushZoom]").is_visible()
    assert not page.locator("[data-tr=filmBurn]").is_visible()
    page.locator("#transitionGroup").select_option("Tous")
    page.locator("[data-tr=filmBurn]").click()
    assert page.evaluate("findSel().trans")== "filmBurn"
    page.locator("#trDur").fill("1.2")
    page.locator("#trDur").dispatch_event("change")
    assert page.evaluate("findSel().transDur") == 1.2
    capture("10-transitions.png")
    page.evaluate("""() => {
      const old=JSON.stringify(S),time=T,w=cv.width,h=cv.height;
      cv.width=320;cv.height=180;
      for(const c of S.clips){delete c.grade;c.fx=[];c.filter="Aucun";c.f={...FILTERS.Aucun};}
      const c=S.clips[1];c.transDur=.6;T=layout().starts.get(c.id)+.3;
      for(const k of Object.keys(TRANS)){c.trans=k;draw();}
      const m=document.createElement("canvas");m.width=100;m.height=100;const g=m.getContext("2d");g.fillStyle="red";g.fillRect(0,0,100,100);
      applyMask({mask:"ellipse",maskSize:.6},g,100,100);
      if(g.getImageData(0,0,1,1).data[3]!==0||g.getImageData(50,50,1,1).data[3]!==255)throw Error("Mask alpha invalid");
      S=JSON.parse(old);cv.width=w;cv.height=h;seek(time);renderAll();
    }""")
    tab("captions")
    page.locator("#captionFile").set_input_files({"name":"exemple.srt","mimeType":"text/plain","buffer":b"1\n00:00:00,500 --> 00:00:01,500\nBonjour\n\n2\n00:00:02,000 --> 00:00:03,000\nClipix\n"})
    page.wait_for_function("S.texts.filter(x=>x.caption).length===2")
    assert page.evaluate("captionsSrt().includes('Bonjour')")
    capture("11-captions.png")
    with page.expect_download() as srt:
        page.locator("#captionExport").click()
    assert srt.value.suggested_filename.endswith(".srt")
    tab("stickers")
    page.locator("[data-sticker]").first.click()
    assert page.evaluate("findSel().text")== "♥"
    capture("12-stickers.png")
    tab("templates")
    assert page.locator("[data-template]").count()==6
    capture("13-templates.png")
    page.set_viewport_size({"width":430,"height":932})
    page.evaluate("closeProps(); closeLibrary(); seek(1.3)")
    assert not page.locator("#lib").is_visible()
    assert not page.locator("#inspector").is_visible()
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    capture("08-mobile.png")
    # Check actual element rectangles, not just document scrollWidth (which can hide clipping).
    for w,h in [(320,480),(360,640),(390,844),(430,932),(844,390),(932,430)]:
        page.set_viewport_size({"width":w,"height":h})
        page.evaluate("closeProps(); closeLibrary(); seek(1.3)")
        assert page.locator("#tabs button").count()==6
        assert not page.locator("#lib").is_visible()
        assert not page.locator("#inspector").is_visible()
        for ratio in ["9:16","16:9","1:1","4:5"]:
            page.locator("#ratio").select_option(ratio)
            page.wait_for_timeout(120)
            bad=page.evaluate("""() => {
                const a=[];
                for(const id of ["app","topbar","ratio","projectBtn","exportBtn","mobileMenu","view","stage","cv","ctrl","tl","tabs","lib"]){
                    const e=document.getElementById(id),r=e.getBoundingClientRect();
                    if(r.width>0&&r.height>0&&(r.left<-.5||r.top<-.5||r.right>innerWidth+.5||r.bottom>innerHeight+.5))a.push(id+":"+JSON.stringify(r.toJSON()));
                }
                const c=cv.getBoundingClientRect(),s=document.getElementById("stage").getBoundingClientRect();
                if(c.left<s.left-.5||c.right>s.right+.5||c.top<s.top-.5||c.bottom>s.bottom+.5)a.push("canvas outside stage");
                return a;
            }""")
            assert not bad, (w,h,ratio,bad)
        page.locator("#mobileMenu").click()
        assert page.locator("#mobileOptions").is_visible()
        page.locator("#mobileClose").click()
        page.locator("#exportBtn").click()
        box=page.locator("#deliverDialog").bounding_box()
        assert box["x"]>=0 and box["y"]>=0 and box["x"]+box["width"]<=w+1 and box["y"]+box["height"]<=h+1,(w,h,box)
        page.locator("#deliverClose").click()
        capture("mobile-%sx%s.png"%(w,h))
        tab("media")
        box=page.locator("#lib").bounding_box()
        assert box["x"]>=0 and box["y"]>=0 and box["x"]+box["width"]<=w+1 and box["y"]+box["height"]<=h+1,(w,h,box)
        page.locator("#closeLibrary").click()
        assert not page.locator("#lib").is_visible()
        page.locator("#moreTools").click()
        assert page.locator("#toolMenu").is_visible()
        assert page.locator("#toolMenu [data-tool]").count()==7
        page.locator("#toolMenuClose").click()
        page.locator("#timelineMenu").click()
        assert page.locator("#timelineOptions").is_visible()
        page.locator("#timelineClose").click()
    # A real, small video export and the post-export share dialog.
    page.set_viewport_size({"width":1000,"height":760})
    page.evaluate("""() => {S.overlays=[];S.texts=[];S.audios=[];S.clips=S.clips.slice(0,1);const c=S.clips[0];c.out=Math.min(c.out,c.in+1);c.fx=[];delete c.grade;c.trans="none";S.ratio="16:9";syncEls();afterLoad();seek(0);}""")
    page.locator("#exportBtn").click()
    page.locator("#deliverMode").select_option("video")
    page.locator("#deliverSize").select_option("360")
    assert "Taille indicative" in page.locator("#deliverCheck").inner_text()
    page.locator("#deliverFps").select_option("24")
    with page.expect_download(timeout=60000) as video:
        page.locator("#deliverGo").click()
    assert video.value.suggested_filename.endswith((".mp4",".webm"))
    video.value.save_as("/tmp/clipix-check-video")
    assert Path("/tmp/clipix-check-video").stat().st_size>1000
    report=page.evaluate("lastRenderReport")
    assert report["frames"]>0 and report["fps"]==24,report
    print("Render cadence:",report)
    page.locator("#shareDialog").wait_for(state="visible")
    assert page.evaluate("shareFile && shareFile.size>1000")
    assert page.locator("[data-social]").count()==4
    capture("14-share.png")
    page.locator("#shareClose").click()
    page.wait_for_function("shareFile===null")
    tab("audio")
    page.locator("#voiceOpen").click()
    assert page.locator("#voiceDialog").is_visible()
    page.locator("#voiceCancel").click()
    # Analyze a real local PCM source with a known silent interval.
    page.evaluate("""async () => {
      const ac=new OfflineAudioContext(1,48000,16000),buf=ac.createBuffer(1,48000,16000),d=buf.getChannelData(0);
      for(let i=0;i<d.length;i++) if(i<16000||i>=32000)d[i]=.25*Math.sin(i*2*Math.PI*440/16000);
      const analysis=analyzeSignal(buf,0,3),gaps=findSilences(analysis.frames,-45,.6);
      if(Math.abs(analysis.peak-.25)>.001||gaps.length!==1||Math.abs(gaps[0].start-1)>.051||Math.abs(gaps[0].end-2)>.051)throw Error("Signal analysis mismatch");
      if(Math.abs(peakVolume(.5,-6)-1.002374)>.002)throw Error("Peak normalization mismatch");
      const file=new File([pcmWav(buf)],"Silence-test.wav",{type:"audio/wav"});
      await importFiles([file]);const m=Object.values(media).find(x=>x.name===file.name);seek(0);addMedia(m.id);setTab("mix");
    }""")
    page.locator("#audioAssistOpen").click()
    page.wait_for_function("analysisSession?.result != null",timeout=30000)
    page.locator("#detectSilence").click()
    assert page.locator("[data-silence]").count()==1
    capture("19-audio-assistant.png")
    page.locator("#removeSilence").click()
    page.wait_for_function("!document.getElementById('audioAssist').open")
    assert page.evaluate("S.audios.filter(a=>media[a.media]?.name==='Silence-test.wav').length===2")
    page.evaluate("undo()")
    assert page.evaluate("S.audios.filter(a=>media[a.media]?.name==='Silence-test.wav').length===1")
    page.evaluate("""() => {const a=S.audios.find(a=>media[a.media]?.name==="Silence-test.wav");sel={kind:"a",id:a.id};renderAll();}""")
    page.locator("#audioAssistOpen").click()
    page.wait_for_function("analysisSession?.result != null",timeout=30000)
    page.locator("#applyPeak").click()
    assert page.evaluate("Math.abs(findSel().volume-2)<.01")
    # Recovery is opt-in. Test a real browser reload and explicit restoration.
    page.wait_for_function("recoveryAvailable",timeout=10000)
    page.locator("#projectBtn").click()
    assert not page.locator("#recoveryEnable").is_checked()
    page.locator("#recoveryEnable").check()
    page.locator("#projectClose").click()
    assert page.evaluate("saveRecovery(true)")
    assert page.evaluate("!!recoveryEntry && !recoveryBlocked")
    page.reload()
    page.wait_for_function("recoveryAvailable && recoveryBlocked",timeout=15000)
    assert page.evaluate("S.clips.length===0")
    assert page.locator("#startRecover").is_visible()
    page.locator("#startRecover").click()
    page.wait_for_function("!projectBusy && S.clips.length===1 && !recoveryBlocked",timeout=30000)
    page.locator("#projectBtn").click()
    capture("18-recovery.png")
    page.locator("#recoveryEnable").uncheck()
    page.locator("#recoveryDelete").click()
    page.wait_for_function("!recoveryEntry")
    page.locator("#projectClose").click()
    # Title editing: explicit validation, cancellation, style transfer and project roundtrip.
    page.evaluate("""() => {closeLibrary();closeProps();seek(0);addText({text:"Titre initial",size:70,color:"#ffffff",font:"Verdana",stroke:"#000000",sw:0,bg:"",anim:"none"});seek(.5);renderAll();}""")
    page.locator("#trT .item.sel").click()
    page.locator("#timelineTextEdit").fill("Titre modifié")
    assert page.evaluate("findSel().text")=="Titre modifié"
    page.locator("#textCancel").click()
    assert page.evaluate("findSel().text")=="Titre initial"
    page.locator("#trT .item.sel").click()
    page.locator("#timelineTextEdit").fill("Titre validé")
    page.locator("#textApply").click()
    assert page.evaluate("!visualDraft && findSel().text==='Titre validé'")
    page.evaluate("""() => {const t=findSel();Object.assign(t,{rotation:45,opacity:.6,letterSpacing:4,lineSpacing:1.5,shadow:true,gradient:true,exitAnim:"fade",exitDuration:.7});seek(.5);openProps();renderAll();draw();}""")
    capture("23-title-transform.png")
    assert page.evaluate("""async () => {const id=findSel().id;const p=await readProject(await projectArchive());const t=p.state.texts.find(x=>x.id===id);return !!t&&t.rotation===45&&t.opacity===.6&&t.letterSpacing===4&&t.exitAnim==="fade"&&t.exitDuration===.7;}""")
    page.evaluate("closeProps();closeLibrary()")
    # Verify real pixel changes for every effect on the same textured source.
    changes=page.evaluate("""() => {
      const W=160,H=90,results={};for(const [id,m] of Object.entries(FX_MODULES)){
        fxCanvas.width=fxScratch.width=W;fxCanvas.height=fxScratch.height=H;
        const g=fxCtx,im=g.createImageData(W,H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=4*(y*W+x);im.data[i]=(x*7+y*3)%256;im.data[i+1]=(y*9+x)%256;im.data[i+2]=(x*3+y*5)%256;im.data[i+3]=255;}g.putImageData(im,0,0);
        g.save();try{m.run(g,W,H,.63,.85);}finally{g.restore();}
        const out=g.getImageData(0,0,W,H).data;let n=0;for(let i=0;i<out.length;i+=4)if(Math.abs(out[i]-im.data[i])+Math.abs(out[i+1]-im.data[i+1])+Math.abs(out[i+2]-im.data[i+2])>3)n++;results[id]=n;
      }return results;
    }""")
    print("FX pixel changes:",changes,flush=True)
    assert all(v>0 for v in changes.values()),changes
    page.evaluate("sel=null;seek(.3);setTab('fx')")
    assert page.evaluate("!!fxSelection()")
    page.locator("[data-fxadd=letterbox]").click()
    assert page.evaluate("findSel().fx.some(e=>e.id==='letterbox'&&e.on)")
    page.locator("[data-fxadd=letterbox]").click()
    assert page.evaluate("findSel().fx.filter(e=>e.id==='letterbox').length===1")
    assert page.locator("[data-fxadd=letterbox] img").count()==1
    capture("22-fx-easy.png")
    before=page.evaluate("visualDraft.before")
    page.locator("#visualCancel").click()
    assert page.evaluate("JSON.stringify(S)")==before
    page.evaluate("setTab('fx')")
    page.locator("[data-fxadd=letterbox]").click()
    page.locator("#visualApply").click()
    assert page.evaluate("!visualDraft&&findSel().fx.some(e=>e.id==='letterbox')")
    if errors: raise RuntimeError("JS page errors: "+" | ".join(errors[:10]))
    browser.close()
    print("Creator Studio UI, filter/FX/grade/audio and WAV browser checks passed.")
