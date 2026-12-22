import json, urllib.request, datetime
req = urllib.request.Request("https://api.uexcorp.space/2.0/vehicles", headers={"User-Agent": "scu-calculator"})
data = json.load(urllib.request.urlopen(req, timeout=60))["data"]
ships = []
for v in data:
    scu = float(v.get("scu") or 0)
    if scu <= 0: continue
    sizes = [int(x) for x in str(v.get("container_sizes") or "").split(",") if x.strip().isdigit()]
    ships.append({"name": v.get("name_full") or v["name"], "scu": scu, "max": max(sizes, default=32)})
# Never overwrite good data with a broken response
if len(ships) < 80: raise SystemExit(f"Only {len(ships)} ships returned; keeping old file")
ships.sort(key=lambda s: s["name"])
try: old = json.load(open("ships.json"))["ships"]
except Exception: old = None
if ships != old:
    json.dump({"updated": str(datetime.date.today()), "ships": ships}, open("ships.json", "w"), indent=0)
