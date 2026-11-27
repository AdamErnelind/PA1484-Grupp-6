import json
import urllib.error
import urllib.request

API_KEY = "88c347806f764951ba7df2c95a79735b"
AREA_ID = "740000230"
url = f"https://realtime-api.trafiklab.se/v1/departures/{AREA_ID}?key={API_KEY}"

req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})

try:
  with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode("utf-8"))
    print("Toppnycklar:", list(data.keys()))
    for dep in data.get("departures", [])[:5]:
      print(dep)
except urllib.error.HTTPError as e:
  print("HTTP-felkod:", e.code)
  try:
    print("Svar från servern:", e.read().decode("utf-8"))
  except Exception:
    pass