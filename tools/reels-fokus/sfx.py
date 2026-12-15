"""Bikin backsound lo-fi + SFX yang nempel ke animasi, tanpa VO."""
import json, sys, numpy as np, wave
from scipy.signal import butter, sosfilt

SR = 44100
rng = np.random.default_rng(7)


def lp(x, f, o=4):
    return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)


def hp(x, f, o=4):
    return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)


def bp(x, a, b, o=2):
    return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)


def t_(d):
    return np.arange(int(d * SR)) / SR


def place(buf, s, t, g=1.0):
    i = int(t * SR)
    if i < 0:
        s, i = s[-i:], 0
    n = min(len(s), len(buf) - i)
    if n > 0:
        buf[i:i + n] += s[:n] * g


# ---------- SFX ----------
def whoosh(d=0.42):
    t = t_(d); n = rng.standard_normal(len(t))
    out = np.zeros_like(n); seg = 256
    for k in range(0, len(n), seg):  # sapuan bandpass naik
        f = 400 + 3200 * (k / len(n)) ** 1.4
        out[k:k + seg] = bp(n[max(0, k - 2048):k + seg], f * .7, min(f * 1.4, 20000))[-len(n[k:k + seg]):]
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.6
    return out * env * 0.5


def pop(f0=820, f1=360, d=0.09):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 45)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 38) * 0.8


def tick(f=2100, d=0.05):
    t = t_(d)
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 2.01 * t)) * np.exp(-t * 90) * .5


def ding(f=1318.5, d=1.1):
    t = t_(d)
    s = np.sin(2 * np.pi * f * t) + .45 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 4) + .25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 9)
    return s * np.exp(-t * 4.5) * .35


def swell(d=1.2):
    t = t_(d); n = lp(rng.standard_normal(len(t)), 2500)
    return n * (t / d) ** 2.5 * .25


def knock(d=0.12):
    t = t_(d)
    return (np.sin(2 * np.pi * 180 * t) * np.exp(-t * 40) + lp(rng.standard_normal(len(t)), 1500) * np.exp(-t * 70) * .4) * .7


# ---------- musik lo-fi ----------
def note(f, d, vel=1.0):
    t = t_(d)
    s = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3) + .12 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 6)
    s *= (1 + .004 * np.sin(2 * np.pi * 5 * t))  # goyang dikit
    env = np.minimum(1, t / .015) * np.exp(-t * 1.1)
    return s * env * vel


def mtof(m):
    return 440 * 2 ** ((m - 69) / 12)


def music(total, bpm=84):
    beat = 60 / bpm; bar = beat * 4
    L = int((total + 1) * SR); keys = np.zeros(L); drum = np.zeros(L); bass = np.zeros(L)
    prog = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]  # Fmaj7 Em7 Dm7 Cmaj7
    roots = [41, 40, 38, 36]
    kick = lambda: np.sin(2 * np.pi * np.cumsum(55 + 90 * np.exp(-t_(.35) * 30)) / SR) * np.exp(-t_(.35) * 9)
    snare = lambda: bp(rng.standard_normal(int(.22 * SR)), 900, 5000) * np.exp(-t_(.22) * 18) * .5
    hat = lambda: hp(rng.standard_normal(int(.05 * SR)), 7000) * np.exp(-t_(.05) * 80) * .25
    b = 0
    while b * bar < total + 1:
        t0 = b * bar; ch = prog[b % 4]
        for j, m in enumerate(ch):  # chord sedikit di-strum
            place(keys, note(mtof(m), bar * 1.05, .22), t0 + j * .018)
        place(keys, note(mtof(ch[-1] + 12), beat * 1.5, .1), t0 + beat * 2.5)
        place(bass, note(mtof(roots[b % 4]), beat * 1.8, .5), t0)
        place(bass, note(mtof(roots[b % 4] + 7), beat * 1.2, .35), t0 + beat * 2.5)
        if b > 0:  # drum masuk setelah bar pertama
            for k in range(4):
                tb = t0 + k * beat
                if k in (0,): place(drum, kick(), tb, .9)
                if k == 2: place(drum, kick(), tb + beat * .5, .6)
                if k in (1, 3): place(drum, snare(), tb + .012, .7)
                for h in (0, .5):
                    sw = .06 if h else 0
                    place(drum, hat(), tb + h * beat + sw, .8 if h == 0 else .5)
        b += 1
    mix = lp(keys, 3200) * .55 + lp(bass, 600) * .6 + lp(drum, 6000) * .5
    vinyl = hp(rng.standard_normal(L), 1500) * .006
    crk = np.zeros(L); idx = rng.integers(0, L, int(total * 6)); crk[idx] = rng.uniform(-.2, .2, len(idx))
    mix += vinyl + lp(crk, 4000)
    return mix[:L]


def events(data):
    ev = []
    for si, A in enumerate(data["adegan"]):
        s, d, V = A["mulai"], A["durasi"], A["visual"]; tp = V.get("tipe")
        ev.append(("whoosh", s - .12 if si else s, .55))
        span = lambda a, b: (a * d, b * d)
        if tp == "chat":
            ms = V.get("pesan", [])[:4]; a, b = span(.08, .72)
            for i, m in enumerate(ms):
                at = a + ((b - a) * i / (len(ms) - 1) if len(ms) > 1 else 0)
                ev.append(("pop_gue" if m.get("dari") == "gue" else "pop", s + at, .9))
        elif tp == "daftar":
            its = V.get("item", [])[:6]; a, b = span(.06, .62)
            for i in range(len(its)):
                ev.append(("tick", s + a + ((b - a) * i / (len(its) - 1) if len(its) > 1 else 0), .8))
        elif tp == "bandingan":
            for i, _ in enumerate(V.get("baris", [])):
                ev.append(("knock", s + .1 + i * .25, .6)); ev.append(("swell", s + .4 + i * .35 - .2, .7))
        elif tp == "checklist":
            its = V.get("item", [])[:4]; a, b = span(.15, .6)
            for i in range(len(its)):
                at = a + ((b - a) * i / (len(its) - 1) if len(its) > 1 else 0)
                ev.append(("check", s + at + .1, .8))
        elif tp == "teks":
            ev.append(("knock", s + .1, .8)); ev.append(("ding", s + .55, .8))
        elif tp == "vs":
            for i in range(2):
                ev.append(("pop" if i == 0 else "pop_gue", s + .1 + i * d * .35, .9))
        elif tp == "angka":
            ev.append(("pop", s + .05, .9))
        if A.get("label"):
            ev.append(("tick_lo", s + d * .5, .6))
        if A.get("cta"):
            ev.append(("ding_hi", s + d * .55, .9))
    return ev


def build(data, out):
    total = data["total"]
    L = int((total + 1) * SR); fx = np.zeros(L)
    bank = {"whoosh": whoosh, "pop": pop, "pop_gue": lambda: pop(1050, 520), "tick": tick, "tick_lo": lambda: tick(1400),
            "check": lambda: np.concatenate([tick(2400, .04), tick(3200, .06)]), "ding": ding, "ding_hi": lambda: ding(1760),
            "knock": knock, "swell": swell}
    for name, t, g in events(data):
        place(fx, bank[name](), t, g)
    m = music(total)
    # ducking ringan: musik turun dikit tiap ada SFX
    env = np.abs(fx); env = lp(env, 8) * 6; duck = 1 - np.clip(env, 0, .35)
    mix = m * .5 * duck + fx * .9
    t = np.arange(L) / SR
    mix *= np.clip(t / .6, 0, 1) * np.clip((total + .2 - t) / 1.2, 0, 1)
    mix = mix[:int((total + .2) * SR)]
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * .89
    st = np.stack([mix, np.roll(mix, 9)], 1)  # lebarin dikit
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    return events(data)


if __name__ == "__main__":
    sys.path.insert(0, ".")
    import render_video as R
    d = json.load(open(sys.argv[1]))
    for a in d["adegan"]:
        a.pop("kata", None); a.pop("durasi", None)
        n = len(R.words(a.get("vo")))
        a["durasi"] = round(max(3.0, n / 2.3 + 1.3), 2)  # waktu baca, bukan waktu ngomong
    R.normalize(d)
    json.dump(d, open("naskah_novo.json", "w"), ensure_ascii=False)
    ev = build(d, "mix.wav")
    print("total", d["total"], "detik ·", len(ev), "sfx")
