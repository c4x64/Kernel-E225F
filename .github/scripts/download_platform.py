import requests
from bs4 import BeautifulSoup
from urllib.parse import quote

base = "https://opensource.samsung.com"
s = requests.Session()
r = s.get(base + "/uploadSearch?searchValue=" + quote("SM-E225F"), timeout=60)
b = BeautifulSoup(r.content, "html.parser")
tbl = b.find_all("table", class_="tbl-downList")[0]
rows = []
for row in tbl.find_all("tr", class_=""):
    td = row.find_all("td")
    if len(td) < 6:
        continue
    ver = td[2].text.strip()
    try:
        uid = td[5].find("a")["href"].split("'")[1]
    except Exception:
        continue
    rows.append((ver, uid))
print("rows:", rows)
pref = [x for x in rows if "E225FXXS" in x[0]]
ver, uid = max(pref or rows)
print("selected", ver, uid)
m = s.get(f"{base}/downSrcMPop?uploadId={uid}", timeout=60)
soup = BeautifulSoup(m.content, "html.parser")
data = {
    "uploadId": uid,
    "downloadPurpose": "AOP",
    "attachIds": soup.find_all("input", type="checkbox")[1]["id"],
    "_csrf": soup.find_all(attrs={"name": "_csrf"})[0]["value"],
    "token": soup.find_all(id="token")[0]["value"].encode("utf-8"),
}
h = {"User-Agent": "Mozilla/5.0", "Content-Type": "application/x-www-form-urlencoded"}
d = s.post(base + "/downSrcCode", data=data, headers=h, stream=True, timeout=120)
cd = d.headers["Content-Disposition"]
name = cd.split("=")[1][1:].replace('"', '').replace(";", "")
print("file", name, d.headers.get("Content-Length"))
with open(name, "wb") as f:
    for c in d.iter_content(1 << 20):
        f.write(c)
open("dlname", "w").write(name)
