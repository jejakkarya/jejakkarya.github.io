"""python3 mix.py <nama>  → render audio dari SND() di <nama>.py, gabung ke <nama>_v.mp4, hasil <nama>-final.mp4"""
import sys, importlib, subprocess
import sndlib as S
for n in sys.argv[1:]:
    m = importlib.import_module(n)
    S.build(getattr(m, "TOTAL", 46.2), m.SND(), f"{n}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{n}_v.mp4", "-i", f"{n}.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "26", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
                    "-shortest", "-movflags", "+faststart", f"{n}-final.mp4"], check=True)
    print(n, "ok ->", f"{n}-final.mp4")
