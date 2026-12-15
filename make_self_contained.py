"""
Copies every image and file the site borrows from Squarespace, Wikimedia and binghamton.edu
into this folder, and rewrites the HTML to use the local copies.

Run it ONCE, before you cancel the Squarespace website plan:
    python make_self_contained.py

Afterwards the site no longer depends on Squarespace. Then upload the whole folder
(including the new "assets" folder) to GitHub.
"""
import hashlib
import os
import re
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(HERE, "assets", "img")
FILE_DIR = os.path.join(HERE, "assets", "files")
os.makedirs(IMG_DIR, exist_ok=True)
os.makedirs(FILE_DIR, exist_ok=True)

PATTERNS = [
    # (regex for the URL, local folder, relative path prefix used in the HTML)
    (r"https://images\.squarespace-cdn\.com/[^\"'\s)]+", IMG_DIR, "assets/img/"),
    (r"https://upload\.wikimedia\.org/[^\"'\s)]+", IMG_DIR, "assets/img/"),
    (r"https://www\.binghamton\.edu/[^\"'\s)]+\.(?:jpg|jpeg|png|webp)", IMG_DIR, "assets/img/"),
    (r"https://bingfinance\.org/s/[^\"'\s)]+", FILE_DIR, "assets/files/"),
]
HEADERS = {"User-Agent": "Mozilla/5.0 (Binghamton Finance Society site backup)"}


def local_name(url, is_file):
    path = urllib.parse.urlparse(url).path
    base = urllib.parse.unquote(os.path.basename(path)) or "file"
    base = re.sub(r"[^A-Za-z0-9._-]+", "-", base).strip("-") or "file"
    if is_file:
        return base  # keep slide/pitch file names readable
    tag = hashlib.md5(url.encode()).hexdigest()[:8]
    root, ext = os.path.splitext(base)
    return f"{root[:60]}-{tag}{ext or '.jpg'}"


def download(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return True
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
            f.write(r.read())
        return True
    except Exception as exc:  # keep going; report at the end
        print(f"  could not download {url}: {exc}")
        return False


html_files = [f for f in os.listdir(HERE) if f.endswith(".html")]
mapping, failed = {}, []
for name in html_files:
    text = open(os.path.join(HERE, name), encoding="utf-8").read()
    for pattern, folder, prefix in PATTERNS:
        for url in set(re.findall(pattern, text)):
            if url in mapping:
                continue
            clean = url.replace("&amp;", "&")
            fname = local_name(clean, folder == FILE_DIR)
            print("downloading", clean)
            if download(clean, os.path.join(folder, fname)):
                mapping[url] = prefix + urllib.parse.quote(fname)
            else:
                failed.append(clean)

for name in html_files:
    p = os.path.join(HERE, name)
    text = open(p, encoding="utf-8").read()
    for url, local in sorted(mapping.items(), key=lambda kv: -len(kv[0])):
        text = text.replace(url, local)
    open(p, "w", encoding="utf-8").write(text)

print(f"\nDone. {len(mapping)} files saved into the assets folder.")
if failed:
    print(f"{len(failed)} could not be downloaded and still point to their old address:")
    for u in failed:
        print("  ", u)
    sys.exit(1)
