import json, urllib.request, urllib.parse, os
os.makedirs("diag/logos", exist_ok=True)
H = {"User-Agent": "MesaConDescuento/1.0 (github.com/cristianignaciod-svg/mesa-con-descuento)"}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60).read()
res = []
for q in ["Cencosud Scotiabank logo", "Tarjeta Cencosud logo", "Cencosud logo"]:
    j = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "list": "search", "srnamespace": 6, "format": "json", "srlimit": 6, "srsearch": q})))
    for x in j["query"]["search"]:
        t = x["title"]
        if t in [r["t"] for r in res]: continue
        ii = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|extmetadata", "iiurlwidth": 500, "titles": t})))
        p = list(ii["query"]["pages"].values())[0]
        if "imageinfo" not in p: continue
        inf = p["imageinfo"][0]
        fn = f"diag/logos/{len(res):02d}.img"
        try: open(fn, "wb").write(get(inf.get("thumburl") or inf["url"]))
        except Exception as e: fn = str(e)
        res.append({"t": t, "file": fn, "lic": (inf.get("extmetadata", {}).get("LicenseShortName") or {}).get("value"), "url": inf.get("descriptionurl")})
json.dump(res, open("diag/logos/_lista.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
