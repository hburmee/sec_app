import json, os, sys, requests
report=sys.argv[1]
token=os.environ["WEBEX_BOT_TOKEN"]
room=os.environ["WEBEX_ROOM_ID"]
build=os.environ.get("BUILD_NUMBER","N/A")
url=os.environ.get("BUILD_URL","N/A")
data=json.load(open(report))
crit=high=0
find=[]
for r in data.get("Results",[]):
    for v in r.get("Vulnerabilities",[]):
        sev=v.get("Severity","")
        if sev in ["CRITICAL","HIGH"]:
            item=f"{sev} {v.get('VulnerabilityID')} – {v.get('PkgName','')}"
            find.append(item)
        if sev=="CRITICAL": crit+=1
        if sev=="HIGH": high+=1
snippet="\n".join(find[:5])
status="FAILED" if crit>0 or high>0 else "SUCCESS"
emoji="🔴" if status=="FAILED" else "🟢"
msg=f"""
{emoji} Build #{build} {status}
CRITICAL: {crit}
HIGH: {high}
Top findings:
{snippet}
Full report: {url}artifact/{report}
"""
requests.post("https://webexapis.com/v1/messages",
    headers={"Authorization":f"Bearer {token}","Content-Type":"application/json"},
    json={"roomId":room,"text":msg})
