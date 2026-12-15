"""Kerangka Reels format fokus (tanpa VO): hook + adegan + jembatan + penutup brand."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
PT = json.load(open(os.path.join(HERE, "parts.json")))

CK = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#2846d8"/><path class="dr" d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="16" stroke-dashoffset="16"/></svg>'
XK = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#e2544b"/><path class="dr" d="M8 8l8 8M16 8l-8 8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="24" stroke-dashoffset="24"/></svg>'
CUR = '<svg class="cur" viewBox="0 0 30 36"><path d="M3 2 L3 29 L10 22 L15 33 L20 31 L15 20 L25 20 Z" fill="#141826" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>'

COMMON_CSS = '''
.tips{width:860px;margin-left:-430px}
.tdoc{background:#fff;border-radius:34px;box-shadow:0 30px 80px rgba(20,24,38,.16);padding:60px 56px 30px}
.tdoc h3{font-family:G;font-size:62px;font-weight:400;margin-bottom:46px;line-height:1.1}
.ck{display:flex;align-items:center;gap:28px;font-size:48px;font-weight:700;margin-bottom:40px;opacity:0;line-height:1.15}
.ck svg{width:76px;height:76px;flex:none}
.chip{display:block;width:max-content;margin:50px auto 0;background:var(--ink);color:#fff;font-family:G;font-size:60px;padding:24px 54px;border-radius:70px;opacity:0;white-space:nowrap}
.chip span{color:var(--mark)}
.chip.y{background:var(--mark);color:var(--ink)}
.cur{position:absolute;left:0;top:0;width:84px;height:100px;opacity:0;z-index:20}
.win{background:#fff;border-radius:30px;box-shadow:0 30px 80px rgba(20,24,38,.18);overflow:hidden;position:relative}
.win .bar{height:76px;background:#f0f2f9;display:flex;align-items:center;padding:0 26px;gap:12px}
.win .bar i{width:20px;height:20px;border-radius:50%;background:var(--grey);display:block}
.win .bar .u{margin-left:16px;height:44px;flex:1;border-radius:22px;background:#fff;font-size:24px;color:var(--muted);display:flex;align-items:center;padding-left:20px;font-weight:600;white-space:nowrap;overflow:hidden}
.poster{position:absolute;inset:0;overflow:hidden}
.c.win{position:absolute}
#wh{width:1000px;margin-left:-500px;margin-top:-720px;text-align:center;font-family:G;font-size:76px;letter-spacing:-1px;line-height:1.1}
'''

POSTER = lambda bg="#2846d8", acc="#ffcf4a": f'<div class="poster" style="background:{bg}"><div style="position:absolute;right:12%;top:10%;width:26%;aspect-ratio:1;border-radius:50%;background:{acc}"></div><div style="position:absolute;left:-10%;bottom:-25%;width:70%;height:55%;border-radius:50%;background:rgba(0,0,0,.18)"></div><div style="position:absolute;left:10%;bottom:22%;width:55%;height:7%;border-radius:20px;background:#fff"></div><div style="position:absolute;left:10%;bottom:12%;width:35%;height:5%;border-radius:20px;background:rgba(255,255,255,.6)"></div></div>'

HELPERS = '''
const hookW=[...document.querySelectorAll("#hook span")].filter(s=>!s.querySelector("span"));
function hookAnim(t,hm=[.9,1.25]){hookW.forEach((w,i)=>{const q=back(P(t,.1+i*.1,.5+i*.1));w.style.opacity=C(q);w.style.transform=`translateY(${(1-q)*50}px)`;});
  if($("hm"))$("hm").style.setProperty("--m",eo(P(t,hm[0],hm[1])));const o=io(P(t,2.2,2.6));st($("hook"),1-o,0,-o*60,1-o*.08);}
function ckAnim(t,pre,n,a0,gap){for(let i=0;i<n;i++){const a=a0+i*gap,q=eo(P(t,a,a+.35)),e=$(pre+i);if(!e)continue;st(e,q,(1-q)*-40,0);
  const d=e.querySelector(".dr");if(d)d.style.strokeDashoffset=(d.getAttribute("stroke-dasharray")|0)*(1-eo(P(t,a+.2,a+.5)));}}
function pop(el,t,a,dy=30){const q=back(P(t,a,a+.4));st(el,C(q*1.4),0,(1-q)*dy,.7+.3*q);return q;}
function mark(id,t,a){$(id).style.setProperty("--m",eo(P(t,a,a+.35)));}
function typingDots(el,t){[...el.children].forEach((d,i)=>{d.style.transform=`translateY(${-Math.max(0,Math.sin((t*7-i*.9)))*12}px)`;});}
function bub(rowId,t,a){const q=back(P(t,a,a+.4)),r=$(rowId);st(r,C(q*1.4),0,(1-q)*30);const b=r.querySelector(".bub");if(b)b.style.transform=`scale(${.6+.4*q})`;}
'''


def page(name, css, body, js, total=46.2, off=-0.8):
    html = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>' + PT["head"] + PT["web"] + COMMON_CSS + css +
            '</style></head><body>\n<div id="bg"></div><div id="dots"></div>\n' + body + PT["end_html"] +
            '<script>' + PT["pre"] + HELPERS +
            'function render(t){t_=t;$("dots").style.transform=`translate(${-t*6}px,${-t*10}px)`;hookAnim(t);\n' + js +
            f'\n t_=t-OFF;cta(t-OFF);t_=t;}}\nconst OFF={off};\n' + PT["endjs"] +
            f'window.render=render;window.TOTAL={total};render(0);\n</script></body></html>')
    open(os.path.join(HERE, name), "w").write(html)


def hook(words, markword):
    """words: list of lines; markword wrapped in <mark id=hm>."""
    out = []
    for line in words:
        out.append(" ".join(f'<span>{w}</span>' if w != markword else f'<span><mark id="hm">{w}</mark></span>' for w in line.split("|")))
    return '<div id="hook" class="c">' + "<br>".join(out) + '</div>\n'


def checklist(id_, title, items, top=-420, icon=CK, extra=""):
    its = "".join(f'<div class="ck" id="{id_}k{i}">{icon if not isinstance(icon, list) else icon[i]}<span>{x}</span></div>' for i, x in enumerate(items))
    return f'<div id="{id_}" class="c tips" style="margin-top:{top}px"><div class="tdoc"><h3>{title}</h3>{its}</div>{extra}</div>\n'
