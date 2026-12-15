import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lib import *
css = '''
#art{width:640px;margin-left:-320px;margin-top:-470px}
#ab{position:relative;width:640px;height:800px;background:#fff;border-radius:30px;box-shadow:0 30px 80px rgba(20,24,38,.16);overflow:hidden}
#ab .ps{position:absolute;inset:30px;border-radius:20px;overflow:hidden}
.pl{position:absolute;opacity:0}
#sent{display:block;width:max-content;margin:40px auto 0;background:#3cc46b;color:#fff;font-family:G;font-size:52px;padding:20px 46px;border-radius:50px;opacity:0}
#plane{position:absolute;left:0;top:0;width:150px;height:150px;opacity:0;z-index:5}
#wk{width:600px;margin-left:-300px;margin-top:-420px}
.pg{position:absolute;left:0;top:0;width:600px;height:640px;border-radius:34px;background:#fff;box-shadow:0 26px 70px rgba(20,24,38,.16);overflow:hidden;transform-origin:center top}
.pg .hd{height:140px;background:var(--ink);color:#fff;font-family:G;font-size:52px;display:flex;align-items:center;justify-content:center;letter-spacing:3px}
.pg .dt{font-family:G;font-size:260px;text-align:center;line-height:1;margin-top:50px}
.pg .dy{text-align:center;font-size:46px;font-weight:700;color:var(--muted);margin-top:16px}
#seen{position:absolute;left:50%;top:700px;margin-left:-260px;width:520px;text-align:center;background:#fff;border-radius:30px;padding:22px 0;font-size:40px;font-weight:700;color:var(--muted);box-shadow:0 12px 30px rgba(20,24,38,.1)}
#seen b{color:#4fb6ff;letter-spacing:-6px}
#city{width:1080px;margin-left:-540px;margin-top:-960px;height:1920px}
#sky{position:absolute;inset:0;background:linear-gradient(#bcd2ff,#eef3ff 70%)}
#bld{position:absolute;left:0;right:0;bottom:0;height:520px}
.bl{position:absolute;bottom:0;background:#9aa6c7;border-radius:10px 10px 0 0}
#road{position:absolute;left:0;right:0;bottom:0;height:200px;background:#5b6178}
#bb{position:absolute;left:190px;top:420px;width:700px}
#bbf{position:relative;height:500px;background:#2a3047;border-radius:20px;padding:22px}
#bbi{position:relative;height:100%;border-radius:12px;overflow:hidden}
#pole{width:40px;height:520px;margin:0 auto;background:#2a3047}
#huh{position:absolute;left:50%;top:1080px;transform:translateX(-50%);opacity:0}
'''
body = hook(["\"Contoh|dulu", "gratis|ya|kak\""], "gratis|ya|kak\"".split("|")[0]) + f'''
<div id="chat" class="c" style="width:940px;margin-left:-470px;margin-top:-220px">
 <div class="row" id="r1"><div class="av">K</div><div class="bub">Bikinin contoh dulu ya kak<small>13.05</small></div></div>
 <div class="row" id="r2"><div class="av" style="visibility:hidden">K</div><div class="bub">Kalau <mark id="cm">cocok</mark>, baru dibayar 🙏<small>13.05</small></div></div>
</div>

<div id="art" class="c"><div id="ab"><div class="ps">
  <div class="pl" id="p0" style="inset:0;background:#2846d8;border-radius:20px"></div>
  <div class="pl" id="p1" style="right:12%;top:10%;width:26%;aspect-ratio:1;border-radius:50%;background:#ffcf4a"></div>
  <div class="pl" id="p2" style="left:-10%;bottom:-25%;width:70%;height:55%;border-radius:50%;background:rgba(0,0,0,.18)"></div>
  <div class="pl" id="p3" style="left:10%;bottom:22%;width:55%;height:7%;border-radius:20px;background:#fff"></div>
  <div class="pl" id="p4" style="left:10%;bottom:12%;width:35%;height:5%;border-radius:20px;background:rgba(255,255,255,.6)"></div>
 </div>{CUR.replace('class="cur"','class="cur" id="c1"')}</div><div id="sent">Terkirim ✓✓</div>
 <svg id="plane" viewBox="0 0 24 24"><path d="M22 2L11 13M22 2l-7 20-4-9-9-4 20-7z" fill="#e7ecff" stroke="#2846d8" stroke-width="1.6" stroke-linejoin="round"/></svg></div>

<div id="wk" class="c"><div class="pg" id="pgB"><div class="hd">MINGGU KE-</div><div class="dt" id="dtB">2</div><div class="dy">tanpa kabar</div></div>
 <div class="pg" id="pgA"><div class="hd">MINGGU KE-</div><div class="dt" id="dtA">1</div><div class="dy">tanpa kabar</div></div>
 <div id="seen">Contoh dikirim · <b>✓✓</b> dibaca</div></div>

<div id="city" class="c"><div id="sky"></div><div id="bld">
  <div class="bl" style="left:0;width:200px;height:380px"></div><div class="bl" style="left:220px;width:160px;height:260px;background:#8b97b8"></div>
  <div class="bl" style="left:700px;width:180px;height:420px"></div><div class="bl" style="left:900px;width:180px;height:300px;background:#8b97b8"></div></div>
  <div id="bb"><div id="bbf"><div id="bbi">{POSTER()}</div></div><div id="pole"></div></div>
  <div id="road"></div>
  <div class="chip y" id="huh" style="margin:0">Lho, <span style="color:#2846d8">kok kenal?</span></div></div>
''' + checklist("tp", "Biar nggak kejadian lagi", ["Contoh = tetap dibayar (DP)", "Tunjukin karya yang udah ada", "Kirim pakai watermark"], -400) + f'''
<div id="wh" class="c">Contoh lo<br><mark id="whm">udah ada di sini</mark></div>
<div id="web" class="c" style="height:1060px;margin-top:-470px"><div class="top"><i></i><i></i><i></i><div class="url">🔗 link-portofolio-lo</div></div>
 <div class="hd"><div class="pp"></div><div><div class="l1"></div><div class="l2"></div></div></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:10px 50px">{"".join(f'<div id="gt{i}" style="position:relative;height:270px;border-radius:20px;overflow:hidden;opacity:0">{POSTER(c,a)}</div>' for i,(c,a) in enumerate([("#2846d8","#ffcf4a"),("#ffcf4a","#e2544b"),("#141826","#ffcf4a"),("#3c5cf0","#fff"),("#e2544b","#ffcf4a"),("#0fa968","#fff")]))}</div>
 <div id="kb" style="position:absolute;left:40px;right:40px;bottom:40px;display:flex;align-items:flex-end;gap:18px;opacity:0"><div class="av" style="width:80px;height:80px;font-size:38px">K</div><div class="bub" style="font-size:44px;padding:24px 34px">Oke kak, langsung lanjut aja</div></div>
</div>
'''
js = '''
  scene($("chat"),2.5,7.9);bub("r1",t,3.0);bub("r2",t,4.2);mark("cm",t,4.8);
  scene($("art"),7.8,14.6);
  {for(let i=0;i<5;i++){const a=8.6+i*.7,q=back(P(t,a,a+.35));st($("p"+i),C(q*1.4),0,0,i?(.4+.6*q):1);}
   const k=Math.min(4,Math.max(0,Math.floor((t-8.6)/.7)));const tg=$("p"+k);
   const cx=320+(Math.sin(t*3)*60),cy=420+Math.cos(t*2.3)*80;st($("c1"),C(P(t,8.3,8.5))*(1-P(t,12.0,12.2)),cx,cy,1);
   const sq=back(P(t,12.6,13.0));st($("sent"),C(sq*1.4),0,(1-sq)*20,.7+.3*sq);
   const pq=P(t,12.5,13.6);st($("plane"),pq>0&&pq<1?1:0,lerp(400,900,io(pq)),lerp(300,-500,io(pq)),lerp(.6,1.2,pq),-15*pq);}
  scene($("wk"),14.5,20.6);
  {const FT=[15.6,16.9,18.2];let k=0;FT.forEach(a=>{if(t>=a)k++;});
   const fl=k<3?P(t,FT[k]-.25,FT[k]):0;$("dtA").textContent=k+1;$("dtB").textContent=k+2;
   $("pgA").style.transform=`rotateX(${fl*-75}deg) translateY(${fl*-40}px)`;$("pgA").style.opacity=1-fl*.9;$("pgB").style.opacity=k<3?1:0;
   if(k>=3){$("dtA").textContent=4;}}
  scene($("city"),20.5,27.6,.6,.45);
  {const pan=io(P(t,20.6,22.6));$("city").style.transform+=` translateY(${lerp(-700,0,pan)}px)`;
   const z=io(P(t,23.0,24.2));$("bb").style.transform=`scale(${1+z*.12})`;
   const hq=back(P(t,24.4,24.8));st($("huh"),C(hq*1.4),0,(1-hq)*30,.7+.3*hq);$("huh").style.transform+=" translateX(-50%)";}
  scene($("tp"),27.5,34.6);ckAnim(t,"tpk",3,28.4,1.2);
  scene($("web"),34.5,40.2);scene($("wh"),34.6,40.2);mark("whm",t,35.2);
  for(let i=0;i<6;i++){const q=back(P(t,35.5+i*.12,35.9+i*.12));st($("gt"+i),C(q*1.4),0,(1-q)*30,.8+.2*q);}
  {const q=back(P(t,37.4,37.8));st($("kb"),C(q*1.4),0,(1-q)*40,.8+.2*q);}
'''
page("contoh_v3.html", css, body, js)
import sndlib as S
SND = lambda: S.intro(6)+[("whoosh",2.4,.6),("notif",3.0,.8),("pop",4.2,.8),("whoosh",7.7,.6)]+[("pop",8.6+i*.7,.5) for i in range(5)]+[("click",9.0,.6),("click",10.4,.6),("click",11.8,.6),("whoosh_s",12.5,.6),("ding",12.65,.6),
 ("whoosh",14.4,.6),("flip",15.4,.9),("flip",16.7,.9),("flip",18.0,.9),("cricket",15.0,.6,4.5),("whoosh",20.4,.6),("swell",21.0,.6),("thud",23.0,.9),("wrong",24.4,.7),
 ("whoosh",27.4,.6)]+S.checks(28.4,1.2,3)+[("whoosh",34.4,.6)]+[("pop",35.5+i*.12,.35) for i in range(6)]+[("notif",37.4,.7)]+S.outro()
