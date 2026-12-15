import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lib import *
css = '''
#mail{width:880px;margin-left:-440px;margin-top:-430px}
#mail .bd{padding:46px 50px 56px}
#mail .from{display:flex;align-items:center;gap:22px;margin-bottom:34px}
#mail .from b{width:84px;height:84px;border-radius:50%;background:var(--blue);color:#fff;font-family:G;font-size:40px;display:flex;align-items:center;justify-content:center}
#mail .from div{font-size:34px;font-weight:700}#mail .from small{display:block;font-size:26px;color:var(--muted);font-weight:500}
#mail h2{font-family:G;font-size:58px;font-weight:400;margin-bottom:30px}
#mail .ln{height:24px;border-radius:12px;background:#e3e6f2;margin-bottom:18px}
#lnk{margin-top:34px;font-size:40px;font-weight:700;color:var(--blue);text-decoration:underline;display:inline-block;padding:8px 14px;border-radius:12px}
#lock{width:860px;margin-left:-430px;margin-top:-460px}
#lock .in{height:700px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;text-align:center}
#lock svg.lk{width:200px;height:200px}
#lock h2{font-family:G;font-size:66px;font-weight:400}
#lock p{font-size:38px;color:var(--muted);font-weight:600}
#req{background:var(--blue);color:#fff;font-family:G;font-size:46px;padding:24px 50px;border-radius:24px}
#wait{position:absolute;left:50%;top:-140px;margin-left:-190px;width:380px;text-align:center;background:var(--ink);color:#fff;font-family:G;font-size:54px;padding:20px 0;border-radius:60px;opacity:0}
#xb{position:absolute;right:20px;top:14px;width:48px;height:48px;border-radius:12px;font-size:40px;line-height:48px;text-align:center;color:var(--muted)}
#stack{width:640px;margin-left:-320px;margin-top:-420px;height:840px}
.ap{position:absolute;left:0;top:0;width:640px;height:800px;background:#fff;border-radius:34px;box-shadow:0 20px 60px rgba(20,24,38,.15);padding:44px;overflow:hidden}
.ap .nm{display:flex;align-items:center;gap:22px;margin-bottom:30px}
.ap .nm b{width:100px;height:100px;border-radius:50%;background:var(--soft)}
.ap .nm i{display:block;height:28px;width:260px;border-radius:14px;background:var(--ink)}
.ap .th{position:relative;height:440px;border-radius:24px;overflow:hidden;opacity:1}
.ap .tag{position:absolute;left:44px;bottom:40px;font-family:G;font-size:40px;padding:14px 30px;border-radius:30px}
.stampx{position:absolute;right:40px;top:60px;font-family:G;font-size:80px;padding:6px 30px;border:9px solid;border-radius:20px;transform:rotate(12deg);opacity:0;background:rgba(255,255,255,.85)}
'''
LOCK = '<svg class="lk" viewBox="0 0 24 24" fill="none" stroke="#141826" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="10" width="16" height="11" rx="2.5" fill="#e7ecff"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/><circle cx="12" cy="15.5" r="1.4" fill="#141826"/></svg>'
body = hook(["Portofolio|lo|masih", "link|Drive?"], "Drive?") + f'''
<div id="mail" class="c win"><div class="bar"><i></i><i></i><i></i><div class="u">Kotak masuk</div></div><div class="bd">
 <div class="from"><b>R</b><div>Rani<small>ke: HRD</small></div></div><h2>Lamaran Desainer Grafis</h2>
 <div class="ln" style="width:92%"></div><div class="ln" style="width:80%"></div><div class="ln" style="width:60%"></div>
 <div id="lnk">Portofolio: drive.google.com/…</div></div>{CUR.replace('class="cur"','class="cur" id="c1"')}</div>

<div id="lock" class="c"><div id="wait">⏳ <span id="wt">0:01</span></div><div class="win" id="lw"><div class="bar"><i></i><i></i><i></i><div class="u">drive.google.com/…</div><div id="xb">✕</div></div>
 <div class="in">{LOCK}<h2>Butuh izin akses</h2><p>Minta akses ke pemilik file</p><div id="req">Minta akses</div></div>{CUR.replace('class="cur"','class="cur" id="c2"')}</div></div>

<div id="stack" class="c">
 <div class="ap" id="a2"><div class="nm"><b></b><i></i></div><div class="th">{POSTER("#0fa968")}</div></div>
 <div class="ap" id="a1"><div class="nm"><b></b><i style="width:200px"></i></div><div class="th">{POSTER("#7a3cff")}</div><div class="tag" style="background:#e9f8ee;color:#1f9a4c">● Langsung kebuka</div><div class="stampx" id="sOk" style="color:#1f9a4c;border-color:#1f9a4c">LANJUT</div></div>
 <div class="ap" id="a0"><div class="nm"><b style="background:#ffe9a8"></b><i style="width:240px"></i></div><div class="th" style="background:#f3f5fc;display:flex;align-items:center;justify-content:center">{LOCK.replace('class="lk"','style="width:180px;height:180px"')}</div><div class="tag" style="background:#fde8e6;color:#e2544b">🔒 Butuh izin</div><div class="stampx" id="sNo" style="color:#e2544b;border-color:#e2544b">LEWAT</div></div>
</div>
''' + checklist("bad", "Link yang bikin HRD kabur", ["Harus minta izin dulu", "Folder campur aduk", "File berat, lama kebuka"], -400, XK) \
    + checklist("good", "Link portofolio yang aman", ["Sekali klik, langsung kebuka", "Rapi per project", "Enak dibuka di HP"], -400) + f'''
<div id="wh" class="c">Satu link,<br><mark id="whm">langsung kebuka</mark></div>
<div id="web" class="c" style="height:1060px;margin-top:-480px"><div class="top"><i></i><i></i><i></i><div class="url" id="wu"></div></div>
 <div style="height:8px;background:#f0f2f9"><div id="ld" style="height:100%;width:0;background:var(--blue)"></div></div>
 <div class="hd"><div class="pp"></div><div><div class="l1"></div><div class="l2"></div></div></div>
 <div id="grid" style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:20px 50px">{"".join(f'<div class="gt" id="gt{i}" style="position:relative;height:290px;border-radius:22px;overflow:hidden;opacity:0">{POSTER(c, a)}</div>' for i,(c,a) in enumerate([("#2846d8","#ffcf4a"),("#ffcf4a","#e2544b"),("#141826","#ffcf4a"),("#3c5cf0","#fff"),("#e2544b","#ffcf4a"),("#0fa968","#fff")]))}</div></div>
'''
js = '''
  scene($("mail"),2.5,8.3);
  {const tx=$("lnk").offsetLeft+250,ty=$("lnk").offsetTop+20,m=io(P(t,5.2,6.2));
   st($("c1"),C(P(t,5.0,5.2)),lerp(700,tx,m),lerp(700,ty,m),t>6.4&&t<6.6?.85:1);
   $("lnk").style.background=t>6.4?"#e7ecff":"transparent";const q=back(P(t,3.6,4.0));$("lnk").style.transform=`scale(${.9+.1*q})`;}
  scene($("lock"),8.2,15.4);
  {const w=pop($("wait"),t,9.6);const sec=Math.max(1,Math.floor(lerp(1,9,P(t,9.6,12.6))));$("wt").textContent="0:0"+sec;
   const x=$("xb"),m=io(P(t,12.4,13.2));st($("c2"),C(P(t,12.2,12.4))*(1-P(t,13.9,14.0)),lerp(560,x.offsetLeft+10,m),lerp(560,x.offsetTop+10,m),t>13.3&&t<13.5?.85:1);
   x.style.background=t>13.2?"#fde8e6":"transparent";x.style.color=t>13.2?"#e2544b":"";
   const cl=io(P(t,13.5,14.0));$("lw").style.transform=`scale(${1-cl*.6})`;$("lw").style.opacity=1-cl;}
  scene($("stack"),15.3,22.0);
  {const ofs=[[0,0,-3],[24,30,2],[48,60,5]];["a0","a1","a2"].forEach((id,i)=>{const e=$(id),o=ofs[i];e.style.transform=`translate(${o[0]}px,${o[1]}px) rotate(${o[2]}deg)`;});
   const sn=back(P(t,16.4,16.7));$("sNo").style.opacity=C(sn*1.4);$("sNo").style.transform=`rotate(12deg) scale(${lerp(2,1,sn)})`;
   const sw=io(P(t,17.3,18.0));$("a0").style.transform=`translate(${-sw*1100}px,${sw*80}px) rotate(${-3-sw*20}deg)`;
   const up=io(P(t,17.6,18.2));$("a1").style.transform=`translate(${lerp(24,0,up)}px,${lerp(30,0,up)}px) rotate(${lerp(2,-1,up)}deg)`;
   const so=back(P(t,18.8,19.1));$("sOk").style.opacity=C(so*1.4);$("sOk").style.transform=`rotate(12deg) scale(${lerp(2,1,so)})`;}
  scene($("bad"),21.9,28.3);ckAnim(t,"badk",3,22.7,1.1);
  scene($("good"),28.2,34.6);ckAnim(t,"goodk",3,29.0,1.1);
  scene($("web"),34.5,40.2);scene($("wh"),34.6,40.2);mark("whm",t,35.2);
  {const u="🔗 link-portofolio-lo",n=Math.floor(u.length*P(t,35.0,35.9));$("wu").textContent=u.slice(0,n);
   $("ld").style.width=100*eo(P(t,36.0,36.5))+"%";$("ld").style.opacity=1-P(t,36.6,36.9);
   for(let i=0;i<6;i++){const q=back(P(t,36.4+i*.1,36.8+i*.1));st($("gt"+i),C(q*1.4),0,(1-q)*30,.8+.2*q);}}
'''
page("contoh_v1.html", css, body, js)
SND = lambda: __import__("sndlib").intro(5)+[("whoosh",2.4,.6),("notif",3.6,.6),("click",6.45,1.0),("whoosh",8.1,.6),("pop",9.6,.6),("clock",9.6,.6,3.0,.375),("click",13.35,1.0),("whoosh_s",13.5,.6),
 ("whoosh",15.2,.6),("stamp",16.45,.9),("whoosh_s",17.3,.7),("stamp",18.85,.9),("ding",19.0,.5),("whoosh",21.8,.6)]+[x for i in range(3) for x in [("pop",22.7+i*1.1,.45),("strike",22.9+i*1.1,.5)]]+\
 [("whoosh",28.1,.6)]+__import__("sndlib").checks(29.0,1.1,3)+[("whoosh",34.4,.6),("tick_soft",35.0,.3),("tick_soft",35.3,.3),("tick_soft",35.6,.3),("swell",35.9,.5)]+[("pop",36.4+i*.1,.35) for i in range(6)]+__import__("sndlib").outro()
