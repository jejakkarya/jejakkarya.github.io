import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lib import *
EM = ["🍜","🧾","😂","🐱","📄","🍰","🚗","📸","🧾","🍜","😂","🏖️","🐱","📄","🎂","🍜","📸","😂","🧾","🐶","🍕","📄","😂","🍜"]
BG = ["#ffe9a8","#e7ecff","#fde8e6","#e9f8ee","#f0f2f9","#ffe9d6"]
css = '''
#call{width:900px;margin-left:-450px;margin-top:-470px}
#vid{position:relative;height:620px;background:#1b2140;border-radius:30px;overflow:hidden;display:flex;align-items:center;justify-content:center}
#hrd{width:240px;height:240px;border-radius:50%;background:#3c5cf0;color:#fff;font-family:G;font-size:110px;display:flex;align-items:center;justify-content:center}
#me{position:absolute;right:26px;bottom:26px;width:220px;height:150px;border-radius:20px;background:#2f3760;display:flex;align-items:center;justify-content:center;font-size:70px}
#q{margin-top:-60px;position:relative;z-index:2;display:flex;justify-content:center}
#q div{background:#fff;border-radius:40px;padding:30px 44px;font-size:50px;font-weight:600;box-shadow:0 20px 50px rgba(20,24,38,.15);max-width:820px;text-align:center}
#gal{width:640px;margin-left:-320px;margin-top:-600px;height:1200px;border-radius:70px;background:var(--ink);padding:18px}
#gsc{position:relative;height:100%;border-radius:56px;background:#fff;overflow:hidden}
#gsh{position:absolute;left:0;right:0;top:0;height:170px;background:#fff;z-index:3;padding:70px 34px 0}
#gsh div{height:70px;border-radius:35px;background:#f0f2f9;font-size:34px;color:var(--muted);display:flex;align-items:center;padding-left:30px;font-weight:600}
#gg{position:absolute;left:0;right:0;top:180px;display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:0 8px}
#gg div{height:196px;display:flex;align-items:center;justify-content:center;font-size:90px}
#nf{position:absolute;left:30px;right:30px;top:600px;z-index:4;background:#fff;border-radius:30px;box-shadow:0 20px 50px rgba(20,24,38,.2);padding:40px;text-align:center;font-size:44px;font-weight:700;opacity:0}
#sw{position:absolute;right:-30px;top:120px;font-size:120px;opacity:0;z-index:6}
#call2{width:900px;margin-left:-450px;margin-top:-470px}
#tmr{position:absolute;left:30px;top:26px;background:rgba(255,255,255,.12);color:#fff;font-family:G;font-size:44px;padding:12px 26px;border-radius:30px}
#wave{position:absolute;right:26px;bottom:26px;width:220px;height:150px;border-radius:20px;background:#2f3760;display:flex;align-items:center;justify-content:center;gap:10px}
#wave i{width:14px;border-radius:7px;background:#ffcf4a;display:block}
#eee{margin-top:-60px;position:relative;z-index:2;display:flex;justify-content:flex-end;padding-right:40px}
#eee div{background:var(--blue);color:#fff;border-radius:40px;padding:28px 44px;font-size:52px;font-weight:600}
#shr{width:900px;margin-left:-450px;margin-top:-500px}
#svid{position:relative;height:640px;background:#1b2140;border-radius:30px;overflow:hidden;padding:30px}
#sweb{position:relative;height:100%;background:#fff;border-radius:18px;overflow:hidden}
#sweb .t{height:50px;background:#f0f2f9}
#sweb h5{font-family:G;font-size:44px;font-weight:400;padding:20px 30px 10px}
.cs{display:flex;gap:14px;padding:0 30px}
.cs>div{flex:1;height:260px;border-radius:14px;position:relative;overflow:hidden;opacity:0}
.cs p{font-family:G;font-size:30px;text-align:center}
#ok{margin-top:-60px;position:relative;z-index:2;display:flex;justify-content:center}
#ok div{background:#fff;border-radius:40px;padding:30px 44px;font-size:48px;font-weight:600;box-shadow:0 20px 50px rgba(20,24,38,.15)}
'''
body = hook(["\"Coba|ceritain", "project|terbaik", "kamu\""], "terbaik") + f'''
<div id="call" class="c"><div id="vid"><div id="hrd">H</div><div id="me">🙂</div></div><div id="q"><div id="qb">Coba ceritain project terbaik kamu</div></div></div>

<div id="gal" class="c"><div id="gsc"><div id="gsh"><div id="gs">🔍 </div></div>
 <div id="gg">{"".join(f'<div style="background:{BG[i%6]}">{e}</div>' for i,e in enumerate(EM*2))}</div>
 <div id="nf">Nggak ada hasil buat "desain" 😶</div></div><div id="sw">💦</div></div>

<div id="call2" class="c"><div id="vid" style="position:relative;height:620px;background:#1b2140;border-radius:30px;overflow:hidden;display:flex;align-items:center;justify-content:center"><div id="hrd" style="width:240px;height:240px;border-radius:50%;background:#3c5cf0;color:#fff;font-family:G;font-size:110px;display:flex;align-items:center;justify-content:center">H</div><div id="tmr">00:00</div>
 <div id="wave">{"".join(f'<i id="wv{i}"></i>' for i in range(7))}</div></div><div id="eee"><div id="eb">Eee… sebentar ya…</div></div></div>

<div id="shr" class="c"><div id="svid"><div id="sweb"><div class="t"></div><h5>Case study</h5>
 <div class="cs">{"".join(f'<div id="cs{i}">{POSTER(c,a)}</div>' for i,(c,a) in enumerate([("#c9cde0","#fff"),("#7a3cff","#ffcf4a"),("#2846d8","#ffcf4a")]))}</div>
 <div class="cs" style="margin-top:8px"><p style="flex:1">Masalah</p><p style="flex:1">Proses</p><p style="flex:1">Hasil</p></div></div>
 <div style="position:absolute;right:46px;bottom:46px;width:180px;height:120px;border-radius:16px;background:#3c5cf0;color:#fff;font-family:G;font-size:60px;display:flex;align-items:center;justify-content:center">H</div></div>
 <div id="ok"><div id="okb">Menarik, ceritain prosesnya dong</div></div>
 <div class="chip y" id="rw" style="position:absolute;left:50%;top:-150px;margin:0;transform:translateX(-50%)">Versi siap:</div></div>
''' + checklist("tp", "Siapin sebelum interview", ["1 link portofolio", "3 project andalan", "Cerita: masalah → proses → hasil"], -400) + f'''
<div id="wh" class="c">Satu link<br>buat <mark id="whm">tiap interview</mark></div>
<div id="web" class="c" style="height:1060px;margin-top:-470px"><div class="top"><i></i><i></i><i></i><div class="url">🔗 link-portofolio-lo</div></div>
 <div class="hd"><div class="pp"></div><div><div class="l1"></div><div class="l2"></div></div></div>
 {"".join(f'<div id="pr{i}" style="display:flex;gap:24px;align-items:center;margin:0 50px 22px;padding:22px;border-radius:24px;background:#f3f5fc;opacity:0"><div style="position:relative;width:200px;height:150px;border-radius:16px;overflow:hidden;flex:none">{POSTER(c,a)}</div><div style="font-family:G;font-size:44px">Project andalan #{i+1}</div></div>' for i,(c,a) in enumerate([("#2846d8","#ffcf4a"),("#e2544b","#ffcf4a"),("#0fa968","#fff")]))}
</div>
'''
js = '''
  scene($("call"),2.5,8.2);pop($("q"),t,3.4);
  scene($("gal"),8.1,15.2);
  {const sc=io(P(t,8.6,11.8));$("gg").style.transform=`translateY(${-sc*2200}px)`;
   const w="desain";$("gs").textContent="🔍 "+w.slice(0,Math.floor(w.length*P(t,12.0,12.7)));
   pop($("nf"),t,12.9);const s=back(P(t,13.3,13.6));st($("sw"),C(s*1.4),0,(1-s)*-30+Math.sin(t*6)*6,.6+.4*s);}
  scene($("call2"),15.1,21.6);
  {const s=Math.floor(lerp(0,14,P(t,15.4,20.8)));$("tmr").textContent="00:"+String(s).padStart(2,"0");
   for(let i=0;i<7;i++){$("wv"+i).style.height=(10+Math.abs(Math.sin(t*9+i*1.3))*(t>17&&t<19?60:14))+"px";}
   const q=back(P(t,17.0,17.4));st($("eee"),C(q*1.4),0,(1-q)*30,1);}
  scene($("shr"),21.5,28.4);
  {pop($("rw"),t,21.9);$("rw").style.transform+=" translateX(-50%)";
   for(let i=0;i<3;i++){const q=back(P(t,22.7+i*.6,23.1+i*.6));st($("cs"+i),C(q*1.4),0,(1-q)*30,.8+.2*q);}
   pop($("ok"),t,25.4);}
  scene($("tp"),28.3,34.6);ckAnim(t,"tpk",3,29.1,1.2);
  scene($("web"),34.5,40.2);scene($("wh"),34.6,40.2);mark("whm",t,35.2);
  for(let i=0;i<3;i++){const q=back(P(t,35.6+i*.5,36.0+i*.5));st($("pr"+i),C(q*1.4),(1-q)*-40,0);}
'''
page("contoh_v6.html", css, body, js)
import sndlib as S
SND = lambda: S.intro(6)+[("whoosh",2.4,.6),("ding",2.8,.4),("pop",3.4,.7),("whoosh",8.0,.6),("swell",8.6,.5)]+[("flip",8.7+i*.2,.35) for i in range(15)]+[("typing",12.0,.4,.7),("wrong",12.9,.6),("pop",13.3,.4),
 ("whoosh",15.0,.6),("clock",15.4,.5,5.2,1.0),("cricket",15.6,.6,1.5),("pop_gue",17.0,.7),("whoosh",21.4,.6),("ding",21.9,.6)]+[("pop",22.7+i*.6,.45) for i in range(3)]+[("pop",25.4,.7),("ding_hi",25.6,.5),
 ("whoosh",28.2,.6)]+S.checks(29.1,1.2,3)+[("whoosh",34.4,.6)]+[("pop",35.6+i*.5,.45) for i in range(3)]+S.outro()
