"""Render the offline studio with Python Playwright. Only --video needs FFmpeg."""
import argparse
import base64
import html
from pathlib import Path
import shutil
import subprocess

from playwright.sync_api import sync_playwright

STUDIO = Path(__file__).resolve().parents[1] / "assets" / "studio.html"
NAMES = ["glass", "layout", "number", "sort", "switch", "text", "copy", "bezier"]


def overview(page, files, out):
    creator = html.escape(page.evaluate("studio.creator"))
    tiles = []
    for path in files:
        data = base64.b64encode(path.read_bytes()).decode()
        tiles.append(f'<img alt="{html.escape(path.stem)}" src="data:image/png;base64,{data}">')
    page.set_viewport_size({"width": 1080, "height": 1440})
    page.set_content("""<!doctype html><meta charset="utf-8"><style>
    *{box-sizing:border-box}body{margin:0;background:#121214;color:#fff;padding:0 32px;
    font-family:"Helvetica Neue",Arial,"PingFang SC","Microsoft YaHei",sans-serif}
    header{height:130px;display:flex;align-items:center;justify-content:space-between}
    b{font-size:53px;letter-spacing:-1px}span{color:#b8bdd0;font:600 29px "Helvetica Neue",Arial,sans-serif;letter-spacing:-1px}
    main{display:grid;grid-template-columns:1fr 1fr;gap:12px}
    img{width:502px;height:313.75px;border-radius:15px}
    </style><header><b>8 种 UI 动效</b><span>@""" + creator + """</span></header><main>"""
                     + "".join(tiles) + "</main>")
    page.evaluate("Promise.all([...document.images].map(i=>i.decode()))")
    page.screenshot(path=out / "00-overview.png")


def record(browser, ids, out, source):
    page = browser.new_page(viewport={"width": 1920, "height": 1200})
    page.goto(source.as_uri() + "?shot")
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg",
           "-framerate", "30", "-i", "-", "-an", "-c:v", "libx264", "-threads", "4",
           "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", str(out / "motion.mp4")]
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
        for i in ids:
            print("video", NAMES[i], flush=True)
            page.evaluate("i=>studio.choose(i)", i)
            for k in range(96):
                page.evaluate("t=>studio.render(t)", k / 95)
                encoder.stdin.write(page.screenshot(type="jpeg", quality=96))
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="output directory for generated files")
    parser.add_argument("--id", type=int, choices=range(1, 9), help="one scene (default all)")
    parser.add_argument("--source", type=Path, default=STUDIO, help="custom studio HTML copy")
    parser.add_argument("--frame", type=float, help="still position from 0 to 1 (default poster)")
    parser.add_argument("--video", action="store_true", help="also create a silent 1920×1200 MP4")
    parser.add_argument("--scale", type=float, choices=[1, 2, 2.4, 3, 4], default=2.4)
    args = parser.parse_args()
    if args.frame is not None and not 0 <= args.frame <= 1:
        parser.error("--frame must be between 0 and 1")
    source = args.source.resolve(strict=True)
    if args.video and not shutil.which("ffmpeg"):
        parser.error("--video requires ffmpeg with libx264")
    ids = [args.id - 1] if args.id else list(range(8))
    out = args.directory.resolve()
    out.mkdir(exist_ok=True, parents=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1200, "height": 750},
                                device_scale_factor=args.scale)
        page.goto(source.as_uri() + "?shot")
        paths = []
        for i in ids:
            path = out / f"{i+1:02d}-{NAMES[i]}.png"
            page.evaluate("i=>studio.choose(i)", i)
            if args.frame is not None:
                page.evaluate("t=>studio.render(t)", args.frame)
            page.evaluate("document.fonts.ready")
            page.screenshot(path=path)
            paths.append(path)
            print(path, flush=True)
        if len(ids) == 8:
            overview(page, paths, out)
        if args.video:
            record(browser, ids, out, source)
        browser.close()


if __name__ == "__main__":
    main()
