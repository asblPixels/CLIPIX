#!/usr/bin/env python3
"""Replace the embedded Clipix HTML, preserve the native shell, bump versionCode."""
import argparse, pathlib, struct, zipfile

def bump_version_code(data, target=None):
    data = bytearray(data)
    if len(data) < 8 or struct.unpack_from("<H", data)[0] != 3:
        raise ValueError("Expected binary Android XML manifest")
    res_ids = []
    pos = struct.unpack_from("<H", data, 2)[0]
    while pos + 8 <= len(data):
        kind, header, size = struct.unpack_from("<HHI", data, pos)
        if size < header or header < 8 or pos + size > len(data):
            raise ValueError("Invalid AXML chunk")
        if kind == 0x0180:
            res_ids = list(struct.unpack_from("<" + "I" * ((size-header)//4), data, pos+header))
        if kind == 0x0102:
            ext = pos + header
            start, stride, count = struct.unpack_from("<HHH", data, ext+8)
            for i in range(count):
                off = ext + start + stride*i
                if off+20 > pos+size:
                    raise ValueError("Invalid XML attribute")
                idx = struct.unpack_from("<I", data, off+4)[0]
                if idx < len(res_ids) and res_ids[idx] == 0x0101021b:
                    value_type = data[off+15]
                    if value_type not in (0x10,0x11):
                        raise ValueError("Unexpected versionCode type")
                    old = struct.unpack_from("<I",data,off+16)[0]
                    new = old + 1 if target is None else target
                    if not old < new <= 2100000000:
                        raise ValueError("versionCode must increase")
                    struct.pack_into("<I",data,off+16,new)
                    print(f"versionCode {old} -> {new}")
                    return bytes(data)
        pos += size
    raise ValueError("versionCode attribute not found")

def rebuild(src, html, output, version_code=None, icon_apk=None):
    icons = {}
    if icon_apk:
        with zipfile.ZipFile(icon_apk) as iconzip:
            for name in ("res/drawable/ic_bg.xml", "res/drawable/ic_fg.xml"):
                icons[name] = iconzip.read(name)
                if struct.unpack_from("<H", icons[name])[0] != 3:
                    raise ValueError("Icon must be compiled binary XML")
    with zipfile.ZipFile(src) as orig, zipfile.ZipFile(output, "w") as new:
        if orig.testzip():
            raise ValueError("Original APK has corrupt ZIP entry")
        found = False
        for item in orig.infolist():
            name = item.filename
            if name.upper().startswith("META-INF/") and name.upper().endswith((".SF",".RSA",".DSA",".EC","MANIFEST.MF")):
                continue
            data = orig.read(item)
            if name == "assets/index.html":
                data = pathlib.Path(html).read_bytes()
                if not data.startswith(b"<!DOCTYPE html>"):
                    raise ValueError("Invalid web entry")
                found = True
            elif name == "AndroidManifest.xml":
                data = bump_version_code(data, version_code)
            elif name in icons:
                data = icons[name]
                print(f"Updated launcher artwork: {name}")
            # Strip old zip extra fields; zipalign adds fresh alignment.
            item.extra = b""
            new.writestr(item,data)
        if not found:
            raise ValueError("Original embedded HTML not found")
    with zipfile.ZipFile(output) as apk:
        assert apk.testzip() is None
        assert apk.read("assets/index.html") == pathlib.Path(html).read_bytes()
        assert "classes.dex" in apk.namelist()

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("original"); p.add_argument("html"); p.add_argument("output")
    p.add_argument("--version-code", type=int)
    p.add_argument("--icon-apk")
    a=p.parse_args()
    rebuild(a.original,a.html,a.output,a.version_code,a.icon_apk)
