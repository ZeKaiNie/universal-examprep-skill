"""Export a design page to PNG with headless Chrome or Chromium.

    python export.py hero.html ../hero-en.png 1280 600 1920 lang=en

Arguments: page, output, page width, page height, output width, optional query string.
The page is rendered at 2x and scaled down, so text stays sharp. Needs Pillow.
Set CHROME to the browser's path if it is not found automatically.
"""
import os, shutil, subprocess, sys, tempfile
from PIL import Image

page, out, w, h, out_w = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
query = sys.argv[6] if len(sys.argv) > 6 else ""
candidates = [os.environ.get("CHROME", ""),
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome") or "", shutil.which("chromium") or "", shutil.which("chromium-browser") or ""]
chrome = next((c for c in candidates if c and os.path.exists(c)), None)
if not chrome:
    sys.exit("Chrome or Chromium not found; set CHROME to its path.")
url = "file:///" + os.path.abspath(page).replace("\\", "/").lstrip("/") + ("?" + query if query else "")
profile = tempfile.mkdtemp(prefix="ecc-render-")
shot = os.path.join(profile, "shot.png")
try:
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    "--user-data-dir=" + profile, "--allow-file-access-from-files", "--virtual-time-budget=3000",
                    "--window-size=%d,%d" % (w, h), "--screenshot=" + shot, url], check=True, capture_output=True, timeout=120)
    im = Image.open(shot).convert("RGB")
    im = im.resize((out_w, round(im.size[1] * out_w / im.size[0])), Image.LANCZOS)
    im.save(out, optimize=True)
    print(out, im.size, os.path.getsize(out) // 1024, "KB")
finally:
    shutil.rmtree(profile, ignore_errors=True)
