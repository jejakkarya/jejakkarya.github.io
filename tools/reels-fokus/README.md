# Reels format fokus (tanpa VO)

Alat buat bikin Reels Jejak Karya format baru: **1 objek fokus per adegan, tanpa VO, tanpa subtitle, SFX + backsound lo-fi, ±46 detik, 1080×1920**. Contoh yang udah di-approve Oky ada di `contoh/v1.py` s/d `v6.py` (K-261209-01 s/d 06). **Baca minimal 2 contoh sebelum bikin.**

## Prinsip (wajib)
1. **Mata penonton cuma fokus ke 1 titik.** Tiap adegan = 1 objek di tengah (chat, HP, kalender, folder, jam, laptop, kartu). Nggak ada judul nempel terus, nggak ada subtitle, nggak ada label samping.
2. **Teks cuma di dalam objek** (isi bubble chat, nama file, angka, tombol, catatan tempel), maks ±5 kata per elemen. Pengecualian: hook 2 detik pertama, kartu checklist/tips (3–4 poin pendek), dan headline jembatan CTA.
3. **Ceritanya kebaca tanpa suara**: masalah → makin parah (eskalasi: waktu jalan, tumpukan naik, angka naik) → punchline visual → solusi (kartu checklist) → **jembatan CTA yang nyambung ke konteks konten** → penutup brand (otomatis).
4. **Gerak yang ngarahin mata**: objek muncul pakai pop/slide, kamera zoom/geser, objek berubah jadi objek berikutnya. Jangan ada adegan diam > 2 detik.
5. **Jangan klaim yang belum terbukti**: angka di video cuma ilustrasi (jam, tanggal, revisi ke-N), bukan statistik. Grafik tanpa angka. Harga paket jangan ditampilin.
6. Tanpa logo/brand nyata, tanpa wajah orang nyata. Emoji boleh di bubble chat.

## Struktur waktu (TOTAL 46,2 detik)
| Detik | Isi |
|---|---|
| 0–2,6 | Hook: teks besar, 1 frasa di-stabilo (`hook()`), otomatis hilang |
| 2,5–34,6 | 4–5 adegan, ±6–7 detik per adegan (`scene(el, mulai, selesai)`) |
| 34,5–40,2 | **Jembatan CTA kontekstual**: headline `#wh` + mockup halaman portofolio `#web` yang isinya nyambung ke topik |
| 40,2–46,2 | Penutup brand (logo + "Jasa bikin website portofolio" + "Cek contohnya di link bio") — otomatis dari `page()` |

Contoh jembatan: "Satu link, langsung kebuka" (link Drive), "Tulis jelas di layanan lo" (file mentah), "Contoh lo udah ada di sini" (contoh gratis), "Satu link buat tiap interview".

## Cara kerja
```bash
cd tools/reels-fokus
pip install playwright numpy scipy pillow --break-system-packages && python3 -m playwright install chromium   # kalau belum ada
cp contoh/v1.py k261216.py        # nama file = ID tanpa strip, huruf kecil (modul python)
# edit: css, body (HTML), js (animasi), SND (efek suara). page("k261216.html", css, body, js)
python3 k261216.py                 # tulis k261216.html
./shot.sh k261216 1.8 6 11 16 21 27 32 37.5 43   # → ks_k261216.jpg (grid 4 kolom), LIHAT pakai Read
# ulangi edit + shot sampai semua frame rapi
PAGE=k261216.html OUT=k261216_v python3 rec.py video    # ±3–5 menit, video tanpa suara
python3 mix.py k261216             # audio + gabung → k261216-final.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 k261216-final.mp4   # harus ±46
```
Upload ke Drive dengan nama **`<ID>-final.mp4`** (contoh `K-261124-08-final.mp4`), video/mp4, ukuran idealnya < 4 MB (crf 26 di mix.py udah cukup).

## Helper (lib.py)
- `hook(["Baris|satu", "baris|dua"], "kata")` → teks hook, kata ke-2 arg di-stabilo.
- `checklist(id, judul, [poin...], top=-420, icon=CK|XK)` → kartu tips; animasikan `ckAnim(t, id+"k", n, mulai, jeda)`.
- `CUR` kursor (ganti `class="cur"` jadi `class="cur" id="c1"`), `POSTER(bg, aksen)` poster mini.
- JS: `scene(el,a,b)` masuk/keluar adegan, `pop(el,t,a)`, `bub(rowId,t,a)` bubble chat, `mark(id,t,a)` stabilo, `typingDots(el,t)`, `P(t,a,b)`, `eo/io/back` easing, `lerp`, `st(el,opacity,x,y,scale,rot)`.
- Kelas siap pakai: `.c` (objek di tengah layar, atur `width/margin-left/margin-top`), `.win` (jendela/browser), `.tdoc/.ck` (kartu), `.chip`/`.chip.y` (pil teks), chat `#chat .row .av .bub` (`.row.me` = bubble kita).
- Suara (sndlib.py): `intro(n)`, `outro()`, `checks(mulai,jeda,n)`, dan efek `whoosh, pop, pop_gue, notif, buzz, typing, click, flip, thud, ding, ding_hi, strike, wrong, sparkle, tada, clock, cricket, swell, stamp, cash, check`. Format event: `("nama", detik, volume[, argumen])`. Kasih `whoosh` tiap pergantian adegan dan suara yang pas tiap objek muncul.

## Jebakan yang pernah kejadian
- **ID bentrok** sama elemen bawaan: jangan pakai id `end`, `d1`, `d2`, `lb`, `fill`, `grid` buat elemenmu (pakai nama lain).
- Selector CSS `.x div{...}` ikut kena ke div di dalam `POSTER` → pakai `.x>div`.
- Elemen `position:absolute` di dalam objek: induknya harus punya `position:relative`.
- Teks/objek keluar layar kanan: elemen yang mau di-tengah-in pakai `left:50%` + `transform` / inner `left:-50%`.
- Selalu cek frame di **setiap** adegan + jembatan + penutup sebelum render video (render lama).
