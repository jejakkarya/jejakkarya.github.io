import asyncio, sys, os, subprocess
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30


async def main(mode, args):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("file://" + os.path.join(HERE, os.environ.get("PAGE","fokus.html")))
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(300)
        if errs:
            raise SystemExit("; ".join(errs))
        if mode == "frames":
            for t in args:
                await pg.evaluate(f"render({t})")
                await pg.screenshot(path=f"k_{t}.jpg", type="jpeg", quality=80)
        else:
            total = await pg.evaluate("window.TOTAL")
            tmp = os.environ.get("OUT","fokus_v")+".part.mp4"
            proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                     "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
            for i in range(int(round(total * FPS))):
                await pg.evaluate(f"render({i / FPS})")
                proc.stdin.write(await pg.screenshot(type="jpeg", quality=92))
            proc.stdin.close()
            assert proc.wait() == 0
            os.replace(tmp, os.environ.get("OUT","fokus_v")+".mp4")
        await b.close()

asyncio.run(main(sys.argv[1], [float(x) for x in sys.argv[2:]]))
