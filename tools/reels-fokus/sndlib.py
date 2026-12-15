import numpy as np, wave
from sfx import *

def notif(): return np.concatenate([ding(1568,.16)*1.3, ding(2093,.45)*1.1])
def typing(d=.9):
    out=np.zeros(int(d*SR))
    for k in range(int(d/.11)): place(out, tick(3000+rng.integers(-400,400),.03)*.45, k*.11)
    return out
def buzz(d=.4):
    t=t_(d); return np.sin(2*np.pi*165*t)*(0.5+0.5*np.sign(np.sin(2*np.pi*28*t)))*np.exp(-t*3)*.35
def flip():
    t=t_(.1); return hp(rng.standard_normal(len(t)),2200)*np.exp(-t*40)*.5
def strike():
    t=t_(.3); return bp(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*12)*.5
def wrong():
    t=t_(.35); return (np.sign(np.sin(2*np.pi*220*t))*.15+np.sin(2*np.pi*233*t)*.2)*np.exp(-t*7)
def sparkle():
    out=np.zeros(int(.9*SR))
    for k in range(8): place(out, ding(2000+rng.integers(0,2500),.25)*.35, k*.06)
    return out
def tada():
    out=np.zeros(int(1.6*SR))
    for i,f in enumerate([1046.5,1318.5,1568,2093]): place(out, ding(f,1.3)*.8, i*.07)
    return out
def clockt(d=4.0,step=.5):
    out=np.zeros(int((d+.2)*SR))
    for k in range(int(d/step)): place(out, tick(1700 if k%2 else 1300,.03)*.45, k*step)
    return out
def cricket(d=2.0):
    out=np.zeros(int(d*SR))
    for k in range(int(d/.5)):
        t=t_(.12); place(out, np.sin(2*np.pi*4200*t)*(np.sin(2*np.pi*40*t)>0)*.08*np.exp(-t*10), k*.5)
    return out
def swoosh_out(): return whoosh(.5)*.9
def stamp():
    k=knock()*1.4; n=hp(rng.standard_normal(len(k)),1200)*np.exp(-t_(len(k)/SR)*50)*.3; return k+n
def cash():
    out=np.zeros(int(1.0*SR)); place(out,ding(2637,.8)*.8,0); place(out,ding(3136,.7)*.6,.06); return out

BANK={"whoosh":whoosh,"whoosh_s":lambda:whoosh(.6)*.8,"tick":tick,"tick_soft":lambda:tick(1500,.04),"ding":ding,"ding_hi":lambda:ding(1760),
 "pop":pop,"pop_gue":lambda:pop(1050,520),"notif":notif,"thud":lambda:knock()*1.2,"knock":knock,"click":lambda:tick(1800,.03)*1.2,
 "typing":typing,"buzz":buzz,"flip":flip,"strike":strike,"wrong":wrong,"sparkle":sparkle,"tada":tada,"clock":clockt,"cricket":cricket,
 "swell":swell,"stamp":stamp,"cash":cash,"check":lambda:np.concatenate([tick(2400,.04),tick(3200,.06)])}

def intro(nw=6):
    return [("whoosh",.05,.4)]+[("tick_soft",.1+i*.1,.35) for i in range(nw)]+[("ding",.95,.5)]
def outro(O=-0.8):
    return [("whoosh",40.8+O,.6),("thud",40.95+O,.8),("pop",41.9+O,.5),("pop",42.4+O,.4),("ding_hi",43.2+O,.9)]
def checks(a0,gap,n):
    return [x for i in range(n) for x in [("pop",a0+i*gap,.45),("check",a0+.2+i*gap,.75)]]

def build(T, ev, out):
    L=int((T+1)*SR); fx=np.zeros(L)
    for e in ev:
        n,t,g=e[:3]; s=BANK[n](*e[3:]) if len(e)>3 else BANK[n](); place(fx,s,t,g)
    m=music(T); env=lp(np.abs(fx),8)*6; duck=1-np.clip(env,0,.35)
    mix=m*.5*duck+fx*.9; t=np.arange(L)/SR
    mix*=np.clip(t/.4,0,1)*np.clip((T+.1-t)/1.5,0,1)
    mix=mix[:int(T*SR)]; mix=mix/np.max(np.abs(mix))*.89
    st=np.stack([mix,np.roll(mix,9)],1)
    with wave.open(out,"wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype("<i2").tobytes())
