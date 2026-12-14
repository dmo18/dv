#!/usr/bin/env python3
"""fl511_probe.py Rev 1 - read-only test: can FL511 camera video be played from outside the FL511 site?
For a handful of Broward cameras: get the camera token, get the signed address, read the HLS playlist,
download one video piece and report. Writes nothing anywhere."""
import json, sys, urllib.parse, urllib.request, subprocess, re

UA = {"User-Agent": "Mozilla/5.0"}
def get(url, data=None, headers=None, raw=False):
    h = dict(UA); h.update(headers or {})
    req = urllib.request.Request(url, data=data, headers=h)
    with urllib.request.urlopen(req, timeout=40) as r:
        b = r.read()
        return b if raw else b.decode("utf-8", "replace")

def cams(start, n=100):
    q = {"columns": [{"data": None, "name": ""}, {"name": "sortId", "s": True}, {"name": "region"}, {"name": "county"},
                     {"data": 3, "name": "roadway"}, {"data": 4, "name": "description"}, {"data": 5, "name": ""}],
         "order": [{"column": 1, "dir": "asc"}], "start": start, "length": n, "search": {"value": ""}}
    u = "https://fl511.com/List/GetData/Cameras?query=" + urllib.parse.quote(json.dumps(q)) + "&lang=en"
    return json.loads(get(u, headers={"X-Requested-With": "XMLHttpRequest"}))["data"]

def probe(c):
    im = c["images"][0]
    out = {"id": c["id"], "road": c["roadway"], "loc": c["location"]}
    try:
        tok = get("https://fl511.com/Camera/GetVideoUrl?imageId=%s" % im["id"])
        out["token"] = tok
        sig = get("https://divas.cloud/VDS-API/SecureTokenUri/GetSecureTokenUriBySourceId", data=tok.encode(),
                  headers={"Content-Type": "application/json"}).strip().strip('"')
        out["sig"] = sig
        url = im["videoUrl"] + sig
        pl = get(url, headers={"Origin": "https://dmo18.github.io"})
        out["playlist_head"] = pl[:120].replace("\n", " | ")
        # follow to first media playlist and one piece
        base = url.split("?")[0].rsplit("/", 1)[0] + "/"
        lines = [l for l in pl.splitlines() if l and not l.startswith("#")]
        sub = lines[0]
        suburl = sub if sub.startswith("http") else base + sub
        if "token=" not in suburl:
            suburl += ("&" if "?" in suburl else "?") + sig.lstrip("?")
        pl2 = get(suburl)
        segs = [l for l in pl2.splitlines() if l and not l.startswith("#")]
        s = segs[-1]
        segurl = s if s.startswith("http") else suburl.split("?")[0].rsplit("/", 1)[0] + "/" + s
        if "token=" not in segurl:
            segurl += ("&" if "?" in segurl else "?") + sig.lstrip("?")
        data = get(segurl, raw=True)
        open("/tmp/seg.ts", "wb").write(data)
        pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height", "-of", "csv=p=0", "/tmp/seg.ts"],
                            capture_output=True, text=True)
        out["segment_bytes"] = len(data)
        out["probe"] = pr.stdout.strip().replace("\n", " ; ")
        out["ok"] = bool(pr.stdout.strip())
    except Exception as e:
        out["error"] = str(e)[:200]
        out["ok"] = False
    return out

def main():
    rows = []
    for s in range(0, 5000, 100):
        rows += cams(s)
    pick = [c for c in rows if c["county"] == "Broward" and c["roadway"] in ("I-95", "I-595") and c["images"]
            and c["images"][0].get("videoUrl") and not c["images"][0].get("videoDisabled")][:6]
    print("broward candidates tested:", len(pick))
    good = 0
    for c in pick:
        o = probe(c)
        good += bool(o.get("ok"))
        print(json.dumps(o))
    print("RESULT: %d of %d played" % (good, len(pick)))
    sys.exit(0 if good else 1)

main()
