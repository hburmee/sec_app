import json, sys
report=sys.argv[1]
data=json.load(open(report))
crit=high=0
for r in data.get("Results", []):
    for v in r.get("Vulnerabilities", []):
        if v["Severity"]=="CRITICAL": crit+=1
        if v["Severity"]=="HIGH": high+=1
print("CRITICAL:",crit,"HIGH:",high)
if crit>0 or high>0:
    sys.exit(1)
sys.exit(0)
