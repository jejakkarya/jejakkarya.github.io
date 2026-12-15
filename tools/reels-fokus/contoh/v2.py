import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lib import *
css = '''
#cw{width:900px;margin-left:-450px;margin-top:-520px;height:1040px;background:#eef1f8;border-radius:40px;box-shadow:0 30px 80px rgba(20,24,38,.18);overflow:hidden}
#ch{height:150px;background:#fff;display:flex;align-items:center;gap:24px;padding:0 40px;box-shadow:0 2px 0 #e3e6f2}
#ch b{width:90px;height:90px;border-radius:50%;background:var(--ink);color:#fff;font-family:G;font-size:44px;display:flex;align-items:center;justify-content:center}
#ch .n{font-size:44px;font-weight:700}#ch .s{font-size:32px;color:var(--muted);font-weight:600}
#msgs{padding:40px}
.m{display:flex;margin-bottom:26px;opacity:0}.m.me{justify-content:flex-end}
.m .bb{background:#fff;border-radius:36px 36px 36px 10px;padding:26px 36px;font-size:48px;font-weight:600;max-width:640px;box-shadow:0 8px 20px rgba(20,24,38,.06)}
.m.me .bb{background:var(--blue);color:#fff;border-radius:36px 36px 10px 36px}
.m .bb small{display:block;text-align:right;font-size:26px;opacity:.75;margin-top:6px}
.pdf{display:flex;align-items:center;gap:22px}.pdf i{width:80px;height:96px;border-radius:12px;background:#fff;color:#e2544b;font-style:normal;font-family:G;font-size:28px;display:flex;align-items:center;justify-content:center}
.tk{font-weight:800;letter-spacing:-6px;margin-left:8px}
#day{position:absolute;left:50%;top:760px;margin-left:-170px;width:340px;text-align:center;background:rgba(20,24,38,.8);color:#fff;font-size:34px;font-weight:700;padding:14px 0;border-radius:30px;opacity:0}
#web h4{font-family:G;font-size:54px;font-weight:400;padding:20px 50px 20px}
#fun{width:860px;margin-left:-430px;margin-top:-560px;height:1120px}
#cone{position:absolute;left:130px;top:300px;width:600px;height:520px;clip-path:polygon(0 0,100% 0,62% 100%,38% 100%);background:linear-gradient(#e7ecff,#c9d3ff)}
.fb{position:absolute;left:0;top:0;width:210px;height:130px;border-radius:30px 30px 30px 8px;background:#fff;box-shadow:0 10px 24px rgba(20,24,38,.12);opacity:0;display:flex;align-items:center;justify-content:center;gap:10px}
.fb i{width:24px;height:24px;border-radius:50%;background:var(--grey);display:block}
.deal{position:absolute;left:310px;width:240px;height:96px;border-radius:30px;background:#3cc46b;color:#fff;font-family:G;font-size:48px;display:flex;align-items:center;justify-content:center;opacity:0}
'''
msgs = [("k", 'Kak, rate card-nya dong<small>10.12</small>'),
        ("me", '<div class="pdf"><i>PDF</i>ratecard.pdf</div><small>10.14 <span class="tk" id="tk1">✓✓</span></small>'),
        ("me", 'Gimana kak? 🙂<small>10.02 <span class="tk" id="tk2" style="color:#c9d3ff">✓✓</span></small>')]
body = hook(["\"Rate|card|kak?\"", "terus|ngilang"], "ngilang") + f'''
<div id="cw" class="c"><div id="ch"><b>K</b><div><div class="n">Klien</div><div class="s" id="cs">online</div></div></div>
 <div id="msgs">{"".join(f'<div class="m {"me" if w=="me" else ""}" id="m{i}"><div class="bb">{x}</div></div>' for i,(w,x) in enumerate(msgs))}</div><div id="day">Hari ke-1</div></div>

<div id="fun" class="c"><div id="cone"></div>
 {"".join(f'<div class="fb" id="fb{i}"><i></i><i></i><i></i></div>' for i in range(7))}
 <div class="deal" id="dl0" style="top:880px;left:170px">Deal</div><div class="deal" id="dl1" style="top:880px;left:450px">Deal</div>
 <div class="chip y" id="fchip" style="position:absolute;left:50%;top:60px;margin:0;transform:translateX(-50%)">Yang cocok, bakal lanjut</div></div>
''' + checklist("tp", "Biar rate card lo<br>nggak cuma dibaca", ["Kirim bareng contoh karya", "Tulis apa aja yang didapat", "Follow up sekali, terus lepas"], -400) + f'''
<div id="fu" class="c" style="width:900px;margin-left:-450px;margin-top:-260px"><div class="row me" id="fr"><div class="bub">Halo kak, rate card kemarin masih berlaku sampai akhir bulan ya 🙂<small>10.00</small></div></div>
 <div class="chip" id="fuc">Sekali aja, <span>terus lepas</span></div></div>

<div id="wh" class="c">Harga lebih gampang diterima<br>kalau <mark id="whm">karyanya kelihatan</mark></div>
<div id="web" class="c" style="height:1060px;margin-top:-470px"><div class="top"><i></i><i></i><i></i><div class="url">🔗 link-portofolio-lo</div></div>
 <div class="hd"><div class="pp"></div><div><div class="l1"></div><div class="l2"></div></div></div>
 <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:10px 50px 26px">{"".join(f'<div id="gt{i}" style="position:relative;height:230px;border-radius:20px;overflow:hidden;opacity:0">{POSTER(c)}</div>' for i,c in enumerate(["#2846d8","#e2544b","#141826"]))}</div>
 <h4>Layanan & harga</h4>
 <div class="sv" id="s0" style="opacity:0;display:flex;align-items:center;gap:26px;margin:0 50px 22px;padding:28px 34px;border-radius:26px;background:#f3f5fc;font-size:42px;font-weight:700">📦 Paket desain feed</div>
 <div class="sv" id="s1" style="opacity:0;display:flex;align-items:center;gap:26px;margin:0 50px 22px;padding:28px 34px;border-radius:26px;background:#f3f5fc;font-size:42px;font-weight:700">✏️ Termasuk 2x revisi</div>
</div>
'''
js = '''
  scene($("cw"),2.5,16.4);
  {const A=[3.0,5.0,14.4];A.forEach((a,i)=>{const q=back(P(t,a,a+.4));st($("m"+i),C(q*1.4),0,(1-q)*30,.8+.2*q);});
   $("tk1").style.color=t>6.4?"#7fe0ff":"#c9d3ff";
   let s="online";if(t>4.2&&t<4.9)s="online";if(t>7.0&&t<8.6)s="mengetik…";if(t>9.4)s="terakhir dilihat 10.15";if(t>14.4)s="terakhir dilihat 3 hari lalu";$("cs").textContent=s;
   $("cs").style.color=s=="mengetik…"?"#2846d8":"";
   const dq=pop($("day"),t,10.2);const d=Math.min(3,1+Math.floor(P(t,10.2,13.4)*3));$("day").textContent="Hari ke-"+d;
   $("day").style.opacity=C(dq*1.4)*(1-P(t,13.8,14.1));}
  scene($("fun"),16.3,22.4);
  {const X=[260,400,150,500,220,440,320];for(let i=0;i<7;i++){const a=16.9+i*.32,p=P(t,a,a+1.2);const out=i!=2&&i!=5;
     let x=X[i],y=lerp(140,700,io(Math.min(p*1.4,1)));if(out&&p>.55){const k=io((p-.55)/.45);x+=(i%2?1:-1)*k*600;y=lerp(y,y-120,k);}
     $("fb"+i).style.opacity=p>0&&p<1?(out?1-C((p-.7)/.3):1-C((p-.85)/.15)):0;$("fb"+i).style.transform=`translate(${x}px,${y}px)`;}
   [0,1].forEach(i=>pop($("dl"+i),t,18.4+i*.95));pop($("fchip"),t,20.4);$("fchip").style.transform+=" translateX(-50%)";}
  scene($("tp"),22.3,28.6);ckAnim(t,"tpk",3,23.1,1.1);
  scene($("fu"),28.5,34.6);bub("fr",t,29.1);pop($("fuc"),t,31.0);
  scene($("web"),34.5,40.2);scene($("wh"),34.6,40.2);mark("whm",t,35.2);
  for(let i=0;i<3;i++){const q=back(P(t,35.5+i*.15,35.9+i*.15));st($("gt"+i),C(q*1.4),0,(1-q)*30,.8+.2*q);}
  [0,1].forEach(i=>{const q=back(P(t,36.6+i*.4,37.0+i*.4));st($("s"+i),C(q*1.4),(1-q)*-40,0);});
'''
page("contoh_v2.html", css, body, js)
import sndlib as S
SND = lambda: S.intro(6)+[("whoosh",2.4,.6),("notif",3.0,.8),("pop_gue",5.0,.8),("ding",6.4,.4),("typing",7.0,.4,1.5),("pop",9.4,.3),("pop",10.2,.5),("cricket",10.6,.9,3.2),("pop_gue",14.4,.8),
 ("whoosh",16.2,.6)]+[("pop",16.9+i*.32,.35) for i in range(7)]+[("whoosh_s",18.0,.3),("cash",18.4,.7),("cash",19.35,.6),("pop",20.4,.6),("whoosh",22.2,.6)]+S.checks(23.1,1.1,3)+\
 [("whoosh",28.4,.6),("pop_gue",29.1,.8),("pop",31.0,.6),("whoosh",34.4,.6)]+[("pop",35.5+i*.15,.4) for i in range(3)]+[("pop",36.6,.5),("pop",37.0,.5)]+S.outro()
