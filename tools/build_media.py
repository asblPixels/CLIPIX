#!/usr/bin/env python3
"""Build a self-contained Clipix HTML with a pinned, locally bundled media library.
The unbundled source still works using MediaRecorder. No CDN is contacted at runtime.
"""
from pathlib import Path
import argparse, subprocess, tempfile, shutil, re
p=argparse.ArgumentParser()
p.add_argument("--source",default="index.html")
p.add_argument("--output",default="dist/index.html")
a=p.parse_args()
source=Path(a.source).read_text(encoding="utf-8")
marker="<!-- CLIPIX_MEDIA_BUNDLE -->"
if source.count(marker)!=1:
    raise SystemExit("Media bundle marker missing or duplicated")
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    subprocess.run(["npm","install","--prefix",tmp,"--ignore-scripts","--no-audit","--no-fund","--no-package-lock","mediabunny@1.66.5","esbuild@0.25.12"],check=True)
    (root/"entry.mjs").write_text("export {Input, ALL_FORMATS, BlobSource, CanvasSink, Output, WebMOutputFormat, Mp4OutputFormat, BufferTarget, CanvasSource, AudioBufferSource, Quality, getFirstEncodableVideoCodec, getFirstEncodableAudioCodec} from 'mediabunny';",encoding="utf-8")
    bundle=root/"media.js"
    subprocess.run([str(root/"node_modules"/".bin"/"esbuild"),str(root/"entry.mjs"),"--bundle","--minify","--format=iife","--global-name=ClipixMedia","--platform=browser","--target=es2021","--legal-comments=inline","--outfile="+str(bundle)],check=True)
    js=re.sub(r"</script",r"<\\/script",bundle.read_text(encoding="utf-8"),flags=re.IGNORECASE)
    license_dir=root/"node_modules"/"mediabunny"
    candidates=[f for f in license_dir.iterdir() if f.name.lower().startswith("license") and f.is_file()]
    if not candidates:
        raise SystemExit("Mediabunny license missing")
    license_text=candidates[0].read_text(encoding="utf-8").replace("-->","-- >")
    notice="<!-- Mediabunny 1.66.5, MPL-2.0. Corresponding source: https://github.com/Vanilagy/mediabunny/tree/v1.66.5 ; package: https://www.npmjs.com/package/mediabunny/v/1.66.5\n"+license_text+"\n-->\n"
    dest=Path(a.output)
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(source.replace(marker,notice+"<script>"+js+"</script>"),encoding="utf-8")
    print("Bundled local HTML:",dest,dest.stat().st_size,"bytes")
