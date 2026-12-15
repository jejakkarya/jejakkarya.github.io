import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); from lib import *
COL = [("#2846d8","#ffcf4a"),("#ffcf4a","#e2544b"),("#141826","#ffcf4a"),("#3c5cf0","#fff"),("#e2544b","#ffcf4a"),("#0fa968","#fff"),("#7a3cff","#ffcf4a"),("#ff9f1c","#fff")]
css = '''
#yr{width:900px;margin-left:-450px;margin-top:-560px;height:1120px}
#yl{position:absolute;left:0;right:0;top:0;text-align:center;font-family:G;font-size:200px;line-height:1;letter-spacing:-4px}
#box{position:absolute;left:170px;top:640px;width:560px;height:380px;border-radius:0 0 40px 40px;background:#c9a46a;box-shadow:inset 0 30px 0 #b48d52}
#box p{position:absolute;left:0;right:0;bottom:40px;text-align:center;font-family:G;font-size:46px;color:#5a4220}
.pc{position:absolute;left:0;top:0;width:150px;height:190px;border-radius:16px;overflow:hidden;box-shadow:0 10px 24px rgba(0,0,0,.2);opacity:0}
#fold{width:860px;margin-left:-430px;margin-top:-560px}
#fold .gr{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:30px}
#fold .sl{position:relative;height:240px;border-radius:18px;border:5px dashed #d5d9ea;overflow:hidden}
#fold .hd2{font-family:G;font-size:54px;padding:30px 30px 0}
.note{position:absolute;width:330px;padding:34px 26px;background:var(--mark);font-family:G;font-size:46px;line-height:1.1;text-align:center;box-shadow:0 14px 30px rgba(0,0,0,.15);opacity:0}
#hab{width:900px;margin-left:-450px;margin-top:-540px;height:1080px}
#pj{position:absolute;left:250px;top:120px;width:400px;height:300px;border-radius:26px;overflow:hidden;box-shadow:0 20px 50px rgba(20,24,38,.18)}
#pjd{position:absolute;right:20px;top:20px;background:#3cc46b;color:#fff;font-family:G;font-size:36px;padding:10px 22px;border-radius:24px}
.it{position:absolute;width:280px;height:120px;border-radius:24px;background:#fff;box-shadow:0 12px 30px rgba(20,24,38,.12);display:flex;align-items:center;justify-content:center;text-align:center;font-size:36px;font-weight:700;line-height:1.15;padding:0 18px;opacity:0}
#mini{position:absolute;left:300px;top:800px;width:300px;height:220px}
#mini .bk{position:absolute;left:0;right:0;bottom:0;height:180px;border-radius:22px;background:#5b78f0}
#mini .fr{position:absolute;left:0;right:0;bottom:0;height:160px;border-radius:22px;background:#2846d8;color:#fff;font-family:G;font-size:40px;display:flex;align-items:flex-end;justify-content:center;padding-bottom:24px}
#mo{position:absolute;right:30px;top:24px;font-family:G;font-size:44px;color:var(--blue)}
'''
cards = "".join(f'<div class="pc" id="pc{i}">{POSTER(*COL[i%8])}</div>' for i in range(14))
slots = lambda pre: "".join(f'<div class="sl" id="{pre}{i}">{"<div style=\'position:absolute;inset:0;opacity:0\' class=\'fill\'>"+POSTER(*COL[i%8])+"</div>"}</div>' for i in range(9))
body = hook(["Kerja|3|tahun,", "portofolio|isinya", "2|karya"], "2|karya".split("|")[0]) + f'''
<div id="yr" class="c"><div id="yl">2024</div><div id="box"><p>Project selesai</p></div>{cards}</div>

<div id="fold" class="c win"><div class="bar"><i></i><i></i><i></i><div class="u">📁 Portofolio</div></div><div class="hd2">Portofolio</div><div class="gr">{slots("fs")}</div>
 <div class="note" id="n0" style="left:-60px;top:330px;transform:rotate(-6deg)">Lupa nyimpen</div>
 <div class="note" id="n1" style="right:10px;top:560px;transform:rotate(5deg)">File di laptop kantor</div>
 <div class="note" id="n2" style="left:120px;top:820px;transform:rotate(-3deg)">Kena NDA</div></div>
<div class="chip" id="only" style="position:absolute;left:50%;top:1500px;margin:0;transform:translateX(-50%)">Isinya <span>cuma 2</span></div>

<div id="hab" class="c"><div class="chip y" id="hc" style="margin:0 auto;position:relative;top:-10px">Tiap project kelar, simpan 3 hal</div>
 <div id="pj">{POSTER("#e2544b")}<div id="pjd">✓ Selesai</div></div>
 <div class="it" id="i0" style="left:20px;top:520px">Hasil akhir</div><div class="it" id="i1" style="left:310px;top:520px">Sebelum–sesudah</div><div class="it" id="i2" style="left:600px;top:520px">1 kalimat dampak</div>
 <div id="mini"><div class="bk"></div><div class="fr">Portofolio</div></div></div>

<div id="fil2" class="c win" style="width:860px;margin-left:-430px;margin-top:-560px"><div class="bar"><i></i><i></i><i></i><div class="u">📁 Portofolio</div></div><div style="position:relative"><div class="hd2" style="font-family:G;font-size:54px;padding:30px 30px 0">Portofolio</div><div id="mo">Jan</div></div><div class="gr" style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:30px">{slots("ff").replace('class="sl"','class="sl" style="position:relative;height:240px;border-radius:18px;border:5px dashed #d5d9ea;overflow:hidden"')}</div></div>
<div class="chip" id="fc" style="position:absolute;left:50%;top:1500px;margin:0;transform:translateX(-50%)">Dikit-dikit, <span>jadi penuh</span></div>

<div id="wh" class="c">Biar karya lo<br><mark id="whm">nggak ilang</mark></div>
<div id="web" class="c" style="height:1060px;margin-top:-470px"><div class="top"><i></i><i></i><i></i><div class="url">🔗 link-portofolio-lo</div></div>
 <div class="hd"><div class="pp"></div><div><div class="l1"></div><div class="l2"></div></div></div>
 {"".join(f'<h4 style="font-family:G;font-size:48px;font-weight:400;padding:16px 50px 10px">{y}</h4><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:18px;padding:0 50px 10px">'+"".join(f'<div id="w{r}{i}" style="position:relative;height:200px;border-radius:18px;overflow:hidden;opacity:0">{POSTER(*COL[(r*3+i)%8])}</div>' for i in range(3))+'</div>' for r,y in enumerate(["2026","2025"]))}
</div>
'''
js = '''
  scene($("yr"),2.5,10.2);
  {const Y=[[2.5,"2024"],[5.0,"2025"],[7.4,"2026"]];let k=0;Y.forEach((y,i)=>{if(t>=y[0])k=i;});$("yl").textContent=Y[k][1];
   const yq=back(P(t,Y[k][0],Y[k][0]+.3));$("yl").style.transform=`scale(${.85+.15*yq})`;
   for(let i=0;i<14;i++){const a=3.0+i*.45,p=io(P(t,a,a+.6)),e=$("pc"+i);const sx=(i%2?900:-200)+((i*53)%100),sy=200+(i*37)%200;
     e.style.opacity=t>=a?(p<1?1:0):0;e.style.transform=`translate(${lerp(sx,375,p)}px,${lerp(sy,700,p)-Math.sin(p*Math.PI)*120}px) rotate(${(1-p)*((i%3)-1)*30}deg)`;}}
  scene($("fold"),10.1,22.0);
  {document.querySelectorAll("#fold .fill").forEach((f,i)=>{f.style.opacity=i<2?eo(P(t,10.6+i*.3,10.9+i*.3)):0;});
   const sc=Math.sin(P(t,11.5,13.5)*Math.PI);$("fold").querySelector(".gr").style.transform=`translateY(${-sc*60}px)`;
   const oq=back(P(t,13.6,14.0)),oo=io(P(t,15.6,16.0));st($("only"),C(oq*1.4)*(1-oo),0,(1-oq)*30,.7+.3*oq);$("only").style.transform+=" translateX(-50%)";
   [0,1,2].forEach(i=>{const q=back(P(t,16.4+i*1.1,16.8+i*1.1)),o=io(P(t,21.4,21.9));const e=$("n"+i);e.style.opacity=C(q*1.4)*(1-o);e.style.transform=`rotate(${[-6,5,-3][i]}deg) scale(${.6+.4*q})`;});}
  scene($("hab"),21.9,28.6);
  {pop($("hc"),t,22.4);pop($("pj"),t,22.8,40);
   [0,1,2].forEach(i=>{const a=23.8+i*.7,q=back(P(t,a,a+.4)),f=io(P(t,26.2+i*.25,26.8+i*.25));const e=$("i"+i);
     e.style.opacity=C(q*1.4)*(1-f*.9);e.style.transform=`translate(${f*(300-[20,310,600][i]+10)}px,${f*330}px) scale(${(.7+.3*q)*(1-f*.6)})`;});
   const mb=t>26.9?1+.08*Math.sin(P(t,26.9,27.2)*Math.PI):1;$("mini").style.transform=`scale(${mb})`;}
  scene($("fil2"),28.5,34.6);
  {const M=["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Agu","Sep","Okt","Nov","Des"];const p=P(t,29.0,32.8);$("mo").textContent=M[Math.min(11,Math.floor(p*12))];
   document.querySelectorAll("#fil2 .fill").forEach((f,i)=>{const a=i<2?28.6:29.0+(i-2)*.5,q=back(P(t,a,a+.35));f.style.opacity=C(q*1.4);f.style.transform=`scale(${.7+.3*q})`;});
   const q=back(P(t,33.0,33.4)),o=io(P(t,34.2,34.6));st($("fc"),C(q*1.4)*(1-o),0,(1-q)*30,.7+.3*q);$("fc").style.transform+=" translateX(-50%)";}
  scene($("web"),34.5,40.2);scene($("wh"),34.6,40.2);mark("whm",t,35.2);
  for(let r=0;r<2;r++)for(let i=0;i<3;i++){const a=35.5+r*.6+i*.12,q=back(P(t,a,a+.4));st($("w"+r+i),C(q*1.4),0,(1-q)*30,.8+.2*q);}
'''
page("contoh_v5.html", css, body, js)
import sndlib as S
SND = lambda: S.intro(7)+[("whoosh",2.4,.6),("pop_gue",2.5,.5),("pop_gue",5.0,.6),("pop_gue",7.4,.6)]+[("knock",3.6+i*.45,.35) for i in range(14)]+[("whoosh",10.0,.6),("pop",10.6,.5),("pop",10.9,.5),("cricket",11.3,.8,2.2),("thud",13.6,.8),
 ]+[("pop",16.4+i*1.1,.6) for i in range(3)]+[("whoosh",21.8,.6),("pop",22.4,.6),("ding",22.8,.5)]+[("pop_gue",23.8+i*.7,.5) for i in range(3)]+[("whoosh_s",26.2,.5),("thud",26.9,.7),
 ("whoosh",28.4,.6)]+[("pop",29.0+i*.5,.35) for i in range(7)]+[("ding_hi",33.0,.6),("whoosh",34.4,.6)]+[("pop",35.5+r*.6+i*.12,.35) for r in range(2) for i in range(3)]+S.outro()
