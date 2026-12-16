#!/usr/bin/env python3
"""Submit sungsiwon.github.io URLs to IndexNow (Bing, Naver and other participating engines).
Free protocol: https://www.indexnow.org/documentation
Usage:
  python3 tools/indexnow_submit.py            # submit every URL in sitemap.xml
  python3 tools/indexnow_submit.py URL [URL]  # submit selected URLs
  python3 tools/indexnow_submit.py --dry-run  # print payload only
The key file <key>.txt must be deployed at the site root before submitting."""
import glob, json, os, re, sys, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "sungsiwon.github.io"
ENDPOINT = "https://api.indexnow.org/indexnow"

def find_key():
    for p in glob.glob(os.path.join(ROOT, "*.txt")):
        name = os.path.basename(p)[:-4]
        if re.fullmatch(r"[A-Za-z0-9-]{8,128}", name) and open(p, encoding="utf-8").read().strip() == name:
            return name
    sys.exit("IndexNow key file not found at site root")

def sitemap_urls():
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    return re.findall(r"<loc>(https://sungsiwon\.github\.io/[^<]*)</loc>", sm)

def main():
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry = "--dry-run" in sys.argv
    key = find_key()
    urls = args or sitemap_urls()
    payload = {"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls}
    print(f"key file: https://{HOST}/{key}.txt · URLs: {len(urls)}")
    if dry:
        print(json.dumps(payload, indent=1)); return
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode(), method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            print("HTTP", r.status, r.read().decode(errors="ignore")[:300])
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read().decode(errors="ignore")[:300]); sys.exit(1)

if __name__ == "__main__":
    main()
