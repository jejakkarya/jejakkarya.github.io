import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lib import *
css = '''
#xfer{width:980px;margin-left:-490px;margin-top:-380px;height:760px}
.fd{position:absolute;top:120px;width:330px;text-align:center}
.fd .ic{position:relative;height:250px}
.fd .bk{position:absolute;left:0;right:0;bottom:0;height:210px;border-radius:24px;background:#5b78f0}
.fd .tb{position:absolute;left:0;top:10px;width:140px;height:60px;border-radius:20px 20px 0 0;background:#5b78f0}
.fd .fr{position:absolute;left:0;right:0;bottom:0;height:190px;border-radius:24px;background:#2846d8}
.fd p{font-family:G;font-size:50px;margin-top:20px}
.fl{position:absolute;left:0;top:0;width:170px;height:200px;border-radius:20px;background:#fff;box-shadow:0 12px 30px rgba(20,24,38,.18);display:flex;align-items:flex-end;justify-content:center;padding-bottom:22px;font-family:G;font-size:40px;opacity:0}
.fl b{position:absolute;left:24px;top:24px;width:60px;height:60px;border-radius:14px}
#pbar{position:absolute;left:180px;right:180px;top:620px;height:40px;border-radius:20px;background:#e3e6f2;overflow:hidden}
#pf{height:100%;width:0;background:var(--blue)}
#free{position:absolute;left:50%;top:0;transform:translateX(-50%);opacity:0}
#ice{width:1080px;margin-left:-540px;margin-top:-960px;height:2300px}
#sea{position:absolute;left:0;right:0;top:720px;bottom:0;background:linear-gradient(#b9cbff,#5b78f0)}
#tip{position:absolute;left:390px;top:500px;width:300px;height:230px;background:#fff;clip-path:polygon(50% 0,100% 100%,0 100%)}
#under{position:absolute;left:160px;top:720px;width:760px;height:760px;background:rgba(255,255,255,.85);clip-path:polygon(30% 0,70% 0,100% 45%,82% 100%,18% 100%,0 45%)}
#tipl{position:absolute;left:50%;top:400px;transform:translateX(-50%);font-family:G;font-size:54px;white-space:nowrap;opacity:0}
.ul{position:absolute;left:50%;transform:translateX(-50%);font-size:46px;font-weight:700;color:#1d35ad;white-space:nowrap;opacity:0}
#tags{width:900px;margin-left:-450px;margin-top:-330px;display:flex;gap:40px;justify-content:center}
.pt{position:relative;width:400px;background:#fff;border-radius:34px;box-shadow:0 26px 60px rgba(20,24,38,.15);padding:50px 40px;text-align:center;opacity:0}
.pt h4{font-family:G;font-size:52px;font-weight:400;margin:24px 0 20px}
.pt p{font-size:36px;color:var(--muted);font-weight:600;line-height:1.3}
.pt .pr{display:inline-block;margin-top:30px;font-family:G;font-size:46px;padding:16px 34px;border-radius:30px;background:#e7ecff;color:var(--blue)}
.pt.b .pr{background:var(--mark);color:var(--ink)}
.pt svg{width:110px;height:110px}
'''
FILES = [(".psd", "#31a8ff"), (".ai", "#ff9a00"), (".prproj", "#9999ff"), ("font", "#141826"), ("aset", "#0fa968")]
FOLD = lambda lab, idf: f'<div class="fd" id="{idf}"><div class="ic"><div class="tb"></div><div class="bk"></div><div class="fr"></div></div><p>{lab}</p></div>'
IMG = '<svg viewBox="0 0 24 24" fill="none" stroke="#2846d8" stroke-width="1.6"><rect x="3" y="4" width="18" height="16" rx="3" fill="#e7ecff"/><circle cx="9" cy="10" r="2" fill="#ffcf4a" stroke="none"/><path d="M3 17l5-5 4 4 3-3 6 6"/></svg>'
LAY = '<svg viewBox="0 0 24 24" fill="none" stroke="#141826" stroke-width="1.6" stroke-linejoin="round"><path d="M12 3l9 5-9 5-9-5z" fill="#ffcf4a"/><path d="M3 12l9 5 9-5M3 16l9 5 9-5"/></svg>'
body = hook(["\"File|mentahnya", "sekalian|ya|kak\""], "mentahnya") + f'''
<div id="chat" class="c" style="width:940px;margin-left:-470px;margin-top:-220px">
 <div class="row" id="r1"><div class="av">K</div><div class="bub">Makasih kak, udah ACC! 🙌<small>16.40</small></div></div>
 <div class="row" id="r2"><div class="av" style="visibility:hidden">K</div><div class="bub"><mark id="cm">File mentahnya</mark> sekalian ya<small>16.41</small></div></div>
</div>

<div id="xfer" class="c">{FOLD("Punya lo","fdA").replace('class="fd"','class="fd" style="left:0"')}{FOLD("Klien","fdB").replace('class="fd"','class="fd" style="right:0"')}
 {"".join(f'<div class="fl" id="fl{i}"><b style="background:{c}"></b>{n}</div>' for i,(n,c) in enumerate(FILES))}
 <div id="pbar"><div id="pf"></div></div><div class="chip y" id="free" style="margin:0">Semua. <span style="color:#e2544b">Gratis?</span></div></div>

<div id="ice" class="c"><div id="sea"></div><div id="tip"></div><div id="under"></div>
 <div id="tipl">File jadi (JPG / MP4)</div>
 <div class="ul" id="u0" style="top:840px">Layer & struktur project</div><div class="ul" id="u1" style="top:960px">Aset & font</div>
 <div class="ul" id="u2" style="top:1080px">Cara lo nyusun semuanya</div><div class="ul" id="u3" style="top:1200px">Jam kerja di baliknya</div></div>

<div id="tags" class="c"><div class="pt" id="ptA">{IMG}<h4>File jadi</h4><p>Siap pakai, langsung posting</p><div class="pr">Harga paket</div></div>
 <div class="pt b" id="ptB">{LAY}<h4>+ File mentah</h4><p>Bisa diedit sendiri kapan aja</p><div class="pr">+ biaya</div></div></div>
''' + checklist("tp", "Tulis di penawaran", ["File jadi: termasuk", "File mentah: biaya terpisah", "Hak pakainya dijelasin"], -400) + f'''
<div id="wh" class="c">Tulis jelas<br>di <mark id="whm">layanan lo</mark></div>
<div id="web" class="c" style="height:1000px;margin-top:-440px"><div class="top"><i></i><i></i><i></i><div class="url">🔗 link-portofolio-lo</div></div>
 <div class="hd"><div class="pp"></div><div><div class="l1"></div><div class="l2"></div></div></div>
 <h4 style="font-family:G;font-size:54px;font-weight:400;padding:20px 50px">Layanan</h4>
 {"".join(f'<div class="sv{" hot" if i==1 else ""}" id="s{i}" style="display:flex;align-items:center;gap:26px;margin:0 50px 22px;padding:30px 34px;border-radius:26px;background:{"#fff6d6" if i==1 else "#f3f5fc"};{"outline:6px solid #ffcf4a;" if i==1 else ""}font-size:42px;font-weight:700;opacity:0">{x}</div>' for i,x in enumerate(["🖼️ File jadi (JPG / MP4)","🧩 File mentah: biaya terpisah","✏️ Revisi 2x"]))}
</div>
'''
js = '''
  scene($("chat"),2.5,7.9);bub("r1",t,3.0);bub("r2",t,4.2);mark("cm",t,4.8);
  scene($("xfer"),7.8,15.0);
  {for(let i=0;i<5;i++){const a=8.8+i*.85,p=io(P(t,a,a+.75));const e=$("fl"+i);
     e.style.opacity=t>=a?1:0;e.style.transform=`translate(${lerp(80,730,p)}px,${lerp(260,260,p)-Math.sin(p*Math.PI)*170}px) rotate(${Math.sin(p*Math.PI)*-12}deg) scale(${1-.25*p})`;}
   $("pf").style.width=100*P(t,8.8,13.0)+"%";
   const b=t>13?1+.06*Math.sin(P(t,13.0,13.3)*Math.PI):1;$("fdB").style.transform=`scale(${b})`;
   pop($("free"),t,13.3);$("free").style.transform+=" translateX(-50%)";}
  scene($("ice"),14.9,21.9);
  {pop($("tipl"),t,15.6);$("tipl").style.transform+=" translateX(-50%)";
   const dv=io(P(t,16.6,17.6));$("ice").style.transform+=` translateY(${-dv*220}px)`;
   for(let i=0;i<4;i++){const q=eo(P(t,17.8+i*.7,18.2+i*.7));st($("u"+i),q,0,(1-q)*20);$("u"+i).style.transform+=" translateX(-50%)";}}
  scene($("tags"),21.8,28.2);pop($("ptA"),t,22.4,40);pop($("ptB"),t,23.6,40);
  {const s=t>24.8?1+.05*Math.sin(P(t,24.8,25.1)*Math.PI):1;if(t>24.8)$("ptB").style.transform+=` scale(${s})`;}
  scene($("tp"),28.1,34.6);ckAnim(t,"tpk",3,28.9,1.2);
  scene($("web"),34.5,40.2);scene($("wh"),34.6,40.2);mark("whm",t,35.2);
  for(let i=0;i<3;i++){const q=back(P(t,35.5+i*.5,35.9+i*.5));st($("s"+i),C(q*1.4),(1-q)*-40,0,i==1&&t>37.4?1.03:1);}
'''
page("contoh_v4.html", css, body, js)
import sndlib as S
SND = lambda: S.intro(6)+[("whoosh",2.4,.6),("notif",3.0,.8),("pop",4.2,.8),("whoosh",7.7,.6)]+[x for i in range(5) for x in [("whoosh_s",8.8+i*.85,.35),("pop",9.5+i*.85,.45)]]+[("thud",13.0,.9),("wrong",13.35,.6),
 ("whoosh",14.8,.6),("pop",15.6,.6),("swell",16.4,.6)]+[("pop_gue",17.8+i*.7,.45) for i in range(4)]+[("whoosh",21.7,.6),("pop",22.4,.6),("pop",23.6,.6),("cash",24.8,.7),
 ("whoosh",28.0,.6)]+S.checks(28.9,1.2,3)+[("whoosh",34.4,.6)]+[("pop",35.5+i*.5,.45) for i in range(3)]+[("pop_gue",37.4,.6)]+S.outro()
