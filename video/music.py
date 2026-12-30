# Özgün müzik ve efektler: her film için sıfırdan sentez. music.py 1|2|3 -> m1.wav
import numpy as np, sys, json
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
from playwright.sync_api import sync_playwright
SR=44100; rng=np.random.default_rng(4); n=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto(f'file:///home/claude/video/film{n}.html'); EV=g.evaluate('EV'); DUR=g.evaluate('DUR'); BT=g.evaluate('BT'); b.close()
N=int((DUR+1)*SR); dry=np.zeros((N,2)); wet=np.zeros((N,2))
def m(x): return 440*2**((x-69)/12)
NT={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nt(s):  # 'F#4' -> midi
    k=NT[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
def tt(d): return np.arange(int(d*SR))/SR
def put(x,t,v=1,pan=0,rv=.25):
    i=int(t*SR); 
    if i<0 or i>=N: return
    x=x[:N-i]; L=np.cos((pan+1)*np.pi/4)*1.2; R=np.sin((pan+1)*np.pi/4)*1.2
    dry[i:i+len(x),0]+=x*v*L; dry[i:i+len(x),1]+=x*v*R; wet[i:i+len(x),0]+=x*v*L*rv; wet[i:i+len(x),1]+=x*v*R*rv
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def noi(d): return rng.standard_normal(int(d*SR))
def att(x,a=.004,r=.02): k=int(a*SR); x=x.copy(); x[:k]*=np.linspace(0,1,k); k=int(r*SR); x[-k:]*=np.linspace(1,0,k); return x
def piano(f,d=2.2,br=1): t=tt(d); x=sum((1/k**(1.45/br))*np.sin(2*np.pi*f*k*(1+.0004*k*k)*t+k)*np.exp(-t*(1.1+.75*k)) for k in range(1,9)); return att(x+.05*lp(noi(d),1800)*np.exp(-t*90),.003,.1)*.5
def mar(f,d=1.1): t=tt(d); return att(np.sin(2*np.pi*f*t)*np.exp(-t*6.5)+.32*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*17)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*40),.002)*.6
def pizz(f,d=.7): t=tt(d); return att(sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(6+2.6*k))/k for k in range(1,8)),.002)*.5
def bell(f,d=2.6): t=tt(d); return att(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in ((1,1,2),(2.76,.45,3.6),(5.4,.22,6),(8.9,.1,10))),.002,.2)*.4
def pad(f,d,cut=1500,a=.35): t=tt(d+.5); x=0
def pad(f,d,cut=1500,a=.35):
    t=tt(d+.5); x=np.zeros(len(t))
    for det in (-.0032,0,.0035):
        ph=rng.random()*6.28; v=1+.0016*np.sin(2*np.pi*4.7*t+ph)
        for k in range(1,12):
            if f*k<6000: x+=np.sin(2*np.pi*f*(1+det)*k*t*1+ph*k+.25*np.sin(2*np.pi*4.7*t+ph)*k*.12)/k/(1+(f*k/cut)**2)
    e=np.minimum(1,t/a)*np.minimum(1,np.maximum(0,(d+.5-t)/.5)); return x*e*.13
def bass(f,d=.5): t=tt(d+.12); x=np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.18*np.sin(6*np.pi*f*t)*np.exp(-t*9); return att(np.tanh(1.3*x*np.exp(-t*2.3)),.006,.08)*.62
def kick(v=1): t=tt(.32); return att(np.sin(2*np.pi*(48*t+62*(1-np.exp(-t*28))/28))*np.exp(-t*13),.001)*v
def hat(d=.05): return att(hp(noi(.12),7000)*np.exp(-tt(.12)/d*3.2),.001)*.16
def shk(): x=bp(noi(.13),4200,9500); t=tt(.13); return x*np.exp(-((t-.03)/.03)**2)*.2
def snap(): t=tt(.18); return att(bp(noi(.18),1300,3400)*np.exp(-t*42),.001)*.75
def step(side=0): t=tt(.3); return att(lp(noi(.3),420)*np.exp(-t*26)*1.7+np.sin(2*np.pi*(58*t+26*(1-np.exp(-t*40))/40))*np.exp(-t*17)*.95+bp(noi(.3),1500,4200)*np.exp(-((t-.045)/.022)**2)*.09,.002)
def whoosh(d=.6,up=1): 
    t=tt(d); x=np.zeros(len(t)); bs=[(250,700),(700,1700),(1700,3800),(3800,8000)]; bs=bs if up else bs[::-1]
    for i,(l,h) in enumerate(bs): x+=bp(noi(d),l,h)*np.exp(-((t/d-(.25+i*.17))/.16)**2)*(1-.15*i)
    return x*.32
def tap(): t=tt(.12); return att(np.sin(2*np.pi*(1500*t-2400*t*t))*np.exp(-t*60)+.35*hp(noi(.12),3000)*np.exp(-t*220),.001)*.42
def boom(): t=tt(1.5); return att(np.sin(2*np.pi*(38*t+75*(1-np.exp(-t*12))/12))*np.exp(-t*3.2)*1.15+lp(noi(1.5),900)*np.exp(-t*8)*.6,.002)
def servo(d=.8,a=150,b=260): t=tt(d); f=a+(b-a)*np.sin(np.pi*np.minimum(1,t/d)/2); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph)/k for k in range(1,9)); return att(bp(x,300,2600)*(1+.3*np.sin(2*np.pi*31*t)),.05,.09)*.2
def clunk(): t=tt(.5); return att(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in ((172,.9,15),(431,.6,20),(903,.35,28),(1720,.2,40)))+lp(noi(.5),2600)*np.exp(-t*60)*.7,.001)*.7
def latch(): x=np.zeros(int(.3*SR)); c=clunk()[:int(.25*SR)]*.8; x[:len(c)]+=c; k=att(bp(noi(.05),2000,6000)*np.exp(-tt(.05)*110),.001)*.8; x[:len(k)]+=k; i=int(.055*SR); x[i:i+len(k)]+=k*.7; return x
def heart(): x=np.zeros(int(.5*SR)); t=tt(.2); q=att(np.sin(2*np.pi*(46*t+34*(1-np.exp(-t*30))/30))*np.exp(-t*16),.004); x[:len(q)]+=q; i=int(.17*SR); x[i:i+len(q)]+=q*.7; return x
def breath(d=1.6): t=tt(d); return bp(noi(d),500,2400)*np.sin(np.pi*t/d)**2*.15
def glass(): t=tt(1); return att(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in ((2140,.7,9),(3370,.5,12),(5230,.3,16),(7900,.15,22))),.001)*.36
def riser(d): t=tt(d); return (bp(noi(d),900,5000)*(t/d)**2.4*.3+np.sin(2*np.pi*np.cumsum(180+520*(t/d)**2)/SR)*(t/d)**2*.12)
def buzz(): t=tt(.42); f=np.where(t<.17,196,155.6); x=np.sin(2*np.pi*np.cumsum(f)/SR); return att(lp(np.tanh(3*x),1400)*np.exp(-t*4),.004,.06)*.3
def yes(t0,a='C6',c='G6'): put(bell(m(nt(a)),1.2),t0,.42,0,.4); put(bell(m(nt(c)),1.6),t0+.09,.46,.1,.4)
B=lambda b:b*BT
def chord(s): return [nt(x) for x in s.split()]
def pads(L,v=1,cut=1500):
    for b0,d,s in L:
        for i,q in enumerate(chord(s)): put(pad(m(q),B(d),cut),B(b0),v*.5,(-.5,.5,-.2,.3,0)[i%5],.5)
def ev(k): return [e for e in EV if e[1]==k]
def drums(a,z,k=1,s=1,h=1,sn=1):
    for i in range(int((z-a)*2)):
        t=B(a+i/2)
        if i%2==0 and k: put(kick(),t,.62*k,0,.03)
        if s: put(shk(),t,(.55 if i%2 else .32)*s,.35,.1)
        if h and i%2: put(hat(),t,.5*h,-.3,.1)
        if sn and i%4==2: put(snap(),t,.3*sn,.08,.3)
def arp(L,inst,v,oct=0,div=.5,pat=(0,1,2,3,2,1,2,3),pan=.35,rv=.3):
    for b0,d,s in L:
        q=chord(s)
        for i in range(int(d/div)): put(inst(m(q[pat[i%len(pat)]%len(q)]+12*oct)),B(b0+i*div),v*(1 if i%4==0 else .72),pan*(-1)**i,rv)
def bs(L,v=.62,pat=((0,1),(1.5,.5),(2,1),(3.5,.5))):
    for b0,d,r in L:
        for o,l in pat:
            if o<d: put(bass(m(nt(r)),B(l)*.85),B(b0+o),v,0,.02)
def mel(L,inst,v,rv=.4,pan=0):
    for b0,s in L: put(inst(m(nt(s))),B(b0),v,pan,rv)
if n=='1':
    for t,k,a in ev('step'): put(step(),t,.95 if t<6 else .7,-.4 if a else .4,.35 if t<5 else .15)
    pads([(0,8,'D3 A3 E4')],.55,900); mel([(2,'A5'),(3.5,'E6'),(5,'F#6'),(5.5,'A6'),(6,'D7')],bell,.26)
    put(whoosh(1.1),2.5,.55); put(boom(),4.8,.5,0,.4)
    SC=['D5','E5','F#5','A5','B5','D6','E6','F#6']; CH=['D3 A3 D4 F#4','D3 A3 E4 F#4','B2 F#3 D4 A4','B2 F#3 D4 A4','G2 D3 B3 A4','G2 D3 B3 A4','A2 E3 C#4 B4','A2 E3 C#4 A4']
    for i,(t,k,a) in enumerate(ev('phase')):
        put(bell(m(nt(SC[i]))),t,.5,0,.5); put(mar(m(nt(SC[i])-12)),t,.7,-.2); put(tap(),t,.25); pads([(8+2*i,2,CH[i])],.6,1300)
        for j in range(4): q=chord(CH[i]); put(pizz(m(q[(j+1)%4]+12)),t+j*.3,.34+.03*i,.4*(-1)**j,.3)
        if i>1: put(bass(m(chord(CH[i])[0]),.5),t,.5)
        if i>3: put(kick(),t,.5); put(kick(),t+.6,.4)
        if i>4: [put(shk(),t+j*.3,.45,.3) for j in range(4)]
    put(riser(1.6),12.8,.5)
    pads([(24,8,'A2 E3 A3 D4 E4')],.55,1100)
    for i in range(32): put(tap(),14.4+i*.15,.16 if i%2 else .3,.5*(-1)**i,.1); put(mar(m(nt(['A5','E5','D5','E5'][i%4]))),14.4+i*.15,.17,-.3)
    for i in range(8): put(kick(),14.4+i*.6,.45)
    put(riser(1.8),17.4,.7); put(boom(),19.2,.65,0,.4)
    P4=[(32,'D3 A3 D4 F#4','D2'),(36,'C#3 A3 E4 A4','C#2'),(40,'B2 F#3 D4 F#4','B1'),(44,'G2 D3 B3 D4','G1'),(48,'D3 A3 D4 F#4','D2'),(52,'C#3 A3 E4 A4','C#2'),(56,'E3 B3 E4 G4','E2'),(60,'G2 D3 B3 D4','G1'),(64,'B2 F#3 D4 A4','B1'),(68,'G2 D3 A3 B3 D4','G1')]
    pads([(a,4,c) for a,c,_ in P4],.62,1700); arp([(a,4,c) for a,c,_ in P4],pizz,.5,1); arp([(a,4,c) for a,c,_ in P4],mar,.3,2,.5,(3,2,0,1,3,1,2,0),-.4); bs([(a,4,r) for a,_,r in P4],.66); drums(32,72)
    ML='32:F#5 33:A5 34:B5 34.5:A5 35:F#5 36:E5 37:A5 38:C#6 39:B5 40:D6 41:C#6 42:B5 42.5:A5 43:F#5 44:G5 45:B5 46:D6 48:F#6 49:E6 50:D6 50.5:B5 51:A5 52:C#6 53:E6 54:A5 55:B5 56:G5 57:B5 58:E6 59:D6 60:B5 61:D6 62:G6 64:F#6 65:D6 66:B5 66.5:D6 67:F#6 68:G6 69:F#6 70:D6 71:E6'
    mel([(float(x.split(':')[0]),x.split(':')[1]) for x in ML.split()],piano,.4)
    for t,k,i in ev('sys'):
        if i==0: [put(heart(),t+j*.75,.85,0,.2) for j in range(3)]
        if i==1: [put(bell(m(nt(q)),1),t+.1+j*.1,.16,.5*(-1)**j,.6) for j,q in enumerate('D6 F#6 A6 C#7 E7 A6 D7'.split())]
        if i==2: put(breath(1.1),t+.1,1.5); put(breath(1.1),t+1.2,1.2)
        if i==3: [put(pizz(m(nt('B4')+j*2),.4),t+.1+j*.12,.22,-.6+j*.12,.6) for j in range(10)]
        if i==4: [put(tap(),t+.1+j*.09,.22,rng.uniform(-.8,.8),.4) for j in range(16)]
        if i==5: [put(bass(m(nt(q)),.35),t+.15+j*.3,.42,.2) for j,q in enumerate(['D3','B2','G2','E3','D3'])]
        if i==6: [put(glass(),t+.1+j*.3,.17,.4*(-1)**j,.4) for j in range(6)]
        if i==7: [put(mar(m(nt('B3')+[0,3,5,7,10][j]),.3),t+.1+j*.15,.4,-.2) for j in range(5)]
        if i==8: put(pad(m(nt('D5')),2,2200,.6),t,.5,0,.8)
    for t,k,i in ev('swipe'): put(whoosh(.45),t-.12,.42,.3)
    pads([(72,4,'B2 F#3 B3 D4'),(76,4,'G2 D3 B3 D4'),(80,4,'E3 B3 D4 G4'),(84,2,'A2 E3 A3 D4'),(86,2,'A2 E3 A3 C#4')],.7,1200); mel([(72,'D5'),(74,'C#5'),(75,'B4'),(76.2,'D5'),(78,'B4'),(80.2,'G5'),(82,'E5'),(84.2,'F#5'),(85,'A5'),(86,'C#6'),(87,'E6')],piano,.5)
    for i in range(16): put(step(),B(72+i),.34,.3*(-1)**i,.2)
    bs([(76,4,'G1'),(80,4,'E2'),(84,4,'A1')],.5,((0,2),(2,2)))
    for t,k,i in ev('tap'): put(tap(),t,.9); put(latch(),t+.05,.35,0,.2); yes(t+.12,['F#5','G5','A5'][i],['B5','D6','E6'][i])
    put(riser(1.2),51.6,.45)
    pads([(88,4,'D3 A3 D4 F#4'),(92,4.6,'D3 A3 E4 F#4')],.8,1500); arp([(88,4,'D3 A3 D4 F#4')],pizz,.45,1); mel([(88,'F#5'),(89,'A5'),(90,'D6'),(91,'F#6'),(92,'A6')],bell,.36); mel([(92,'D3'),(92,'A3'),(92.05,'D4'),(92.1,'F#4'),(92.15,'A4')],piano,.6); bs([(88,4,'D2'),(92,3,'D2')],.55,((0,2.5),))
if n=='2':
    pads([(0,8,'A2 E3 B3 C4')],.75,800); mel([(1,'E5'),(2.5,'C5'),(4,'B4'),(5.5,'A4'),(6.5,'E5')],piano,.45,.6); put(whoosh(1.4,0),2.1,.5)
    put(boom(),0,.5,0,.5)
    S2=[(8,4,'A2 E3 A3 C4'),(12,4,'F2 C3 A3 C4')]; pads(S2,.65,1300); arp(S2,pizz,.42,1); bs([(8,4,'A1'),(12,4,'F1')],.5,((0,2),(2,2)))
    for t,k,i in ev('slide'): put(servo(.55,220,330) if i==0 else servo(.55,330,220),t,.22,.2); put(whoosh(.5,i==0),t,.25)
    PC=['A3 C4 E4 A4','F3 A3 C4 F4','C3 G3 C4 E4','E3 G3 B3 E4','D3 A3 D4 F4','C3 G3 C4 E4 G4']
    for i,(t,k,a) in enumerate(ev('pose')): [put(piano(m(q+12),.9),t,.3,(j-1.5)*.3,.3) for j,q in enumerate(chord(PC[i]))]; put(snap(),t,.65,0,.4); put(kick(),t,.7); put(bass(m(chord(PC[i])[0]-12),.4),t,.55); put(whoosh(.3),t-.12,.2,-.3)
    pads([(22,8,'E2 B2 E3 A3 B3')],.6,1000)
    for i in range(32): put(tap(),B(22+i/4),.14 if i%2 else .28,.5*(-1)**i,.1)
    for i in range(8): put(kick(),B(22+i),.4); put(mar(m(nt(['E5','B5','A5','B5'][i%4]))),B(22+i),.3,.2)
    put(riser(1.6),B(30)-1.6,.5)
    pads([(30,2,'F2 C3 A3 E4'),(32,2,'C3 G3 B3 E4'),(34,3,'G2 D3 B3 D4 G4')],.75,1300)
    for i,(t,k,a) in enumerate(ev('word')): put(heart(),t,.8,0,.3); put(bell(m(nt(['A5','B5','D6'][i]))),t,.5,0,.6); [put(piano(m(nt(q))),t+.03*j,.36,(j-1)*.4,.5) for j,q in enumerate([['F4','A4','C5'],['E4','G4','C5'],['G4','B4','D5','G5']][i])]
    put(heart(),20.0,.6,0,.3); put(heart(),21.25,.6,0,.3); put(whoosh(.9),22.8,.5)
    S4=[(37,3,'A2 E3 A3 C4'),(40,3,'F2 C3 F3 A3'),(43,3,'C3 G3 C4 E4'),(46,3,'G2 D3 G3 B3')]; pads(S4+[(49,1,'G2 D3 G3 B3 D4')],.75,1500); arp(S4,mar,.42,1,.5,(0,1,2,3,2,1)); bs([(37,3,'A1'),(40,3,'F1'),(43,3,'C2'),(46,3,'G1')],.55,((0,1.4),(2,.8)))
    for i in range(12): put(kick(),B(37+i),.4 if i%3 else .6); put(shk(),B(37.5+i),.4,.3)
    for t,k,i in ev('tap'): put(tap(),t,.7); put(bell(m(nt(['C6','A5','E6','D6'][i]))),t,.4,0,.5)
    S5=[(50,4,'D3 A3 D4 F4'),(54,4,'F2 C3 A3 C4'),(58,2,'C3 G3 C4 E4'),(60,2,'G2 D3 B3 D4')]; pads(S5,.5,1200); arp(S5,pizz,.52,1,.5,(0,2,1,3)); bs([(50,4,'D2'),(54,4,'F1'),(58,2,'C2'),(60,2,'G1')],.55,((0,.8),(1,.8),(2,.8),(3,.8)))
    for t,k,i in ev('servo'): put(servo(.95 if i==0 else .8,130,230),t,.55,.35,.2)
    for t,k,i in ev('clunk'): put(clunk(),t,.8,.35,.3)
    for t,k,i in ev('lift'): put(servo(1.4,170,340),t,.42,.35,.2); put(whoosh(.7),t,.35,-.3)
    # servis 1
    pads([(62,6,'G2 D3 G3 A3 D4')],.65,1300); 
    for i in range(12): put(pizz(m(nt(['G4','D5','G5','A5'][i%4]))),B(62+i/2),.22+.03*i,.3*(-1)**i)
    for i in range(6): put(kick(),B(62+i),.35+.06*i)
    for t,k,i in ev('chain'):
        for j,q in enumerate(['G3','B3','D4','G4','B4','D5'] if i==0 else ['A3','C4','Eb4','A4','Eb5','A5']): put(mar(m(nt(q))),t+.25+j*.27,.35+.05*j,-.5+j*.2); 
    put(riser(1.9),40.6,.75); hit=lambda t,v:(put(att(bp(noi(.25),700,3200)*np.exp(-tt(.25)*38),.001)*1.5+np.sin(2*np.pi*240*tt(.25))*np.exp(-tt(.25)*30),t,v,0,.45))
    hit(42.5,1); put(boom(),42.5,.95,0,.5); put(whoosh(.7,0),42.52,.9)
    pads([(68,3.9,'C3 G3 C4 E4 G4')],1,2200); mel([(68,'C6'),(68.5,'E6'),(69,'G6'),(70,'E6')],piano,.45); bs([(68,3.6,'C2')],.75); drums(68,71.8)
    put(tap(),44.95,1); put(latch(),44.95,.6); t0=tt(.9); put(att(np.sin(2*np.pi*np.cumsum(330*np.exp(-t0*2.6))/SR)*np.exp(-t0*2),.004)*.5,44.97,.7,0,.3)
    pads([(72,7,'A2 E3 A3 C4'),(79,5,'A2 Eb3 A3 C4')],.75,750); 
    for i in range(7): put(heart(),B(72+i),.6,0,.2)
    for i in range(14): put(pizz(m(nt(['A3','E4','C4','Eb4'][i%4]))),B(72+i/2),.3,.3*(-1)**i)
    hit(49.375,.45); put(clunk(),49.375,.5,0,.4); t0=tt(1.2); put(att(np.sin(2*np.pi*np.cumsum(150*np.exp(-t0*1.4))/SR)*np.exp(-t0*2.4),.004)*.6,49.4,.7,0,.3); mel([(80,'Eb5'),(81,'C5'),(82,'A4')],piano,.4,.6)
    pads([(84,2.5,'F2 C3 A3 C4 E4'),(86.5,2,'G2 D3 B3 D4'),(88.5,4,'C3 G3 C4 D4 E4 G4')],.85,1600); mel([(84,'A5'),(85,'C6'),(86,'E6'),(87,'D6'),(88.5,'G6')],bell,.36); mel([(88.5,'C3'),(88.5,'G3'),(88.55,'C4'),(88.6,'E4'),(88.65,'G4')],piano,.6); bs([(84,2,'F1'),(86.5,2,'G1'),(88.5,3,'C2')],.55,((0,2),)); put(whoosh(.8),53,.35)
if n=='3':
    pads([(0,8,'F2 C3 A3 E4')],.6,1000); 
    for i,q in enumerate('C6 F6 A6 E6 C6 G6 A6 C7 A6 E6 F6 C6 A6 G6 E6 C6'.split()): put(bell(m(nt(q)),1.4),B(i/2),.26,.5*(-1)**i,.6)
    for i in range(16): put(tap(),B(i/2),.2,.4*(-1)**i,.2)
    [put(whoosh(.7),t,.3,p) for t,p in ((.5,-.6),(1.4,.6),(2.4,-.5),(3.1,.4))]; put(riser(1),3.4,.5); put(whoosh(.9,0),3.6,.55); put(boom(),4.4,.5,0,.4)
    C2=[('F2 C3 A3 C4','F1'),('E3 G3 C4 G4','E2'),('D3 A3 D4 F4','D2'),('Bb2 F3 Bb3 D4','Bb1'),('F2 C3 A3 C4','F1'),('C3 G3 Bb3 E4','C2')]; L=[(8+4*i,4,c) for i,(c,_) in enumerate(C2)]
    pads(L,.5,1400); arp(L,mar,.5,1,.5,(0,2,1,3,2,3,1,2)); arp(L,pizz,.26,2,.25,(0,3,2,1),-.4); bs([(8+4*i,4,r) for i,(_,r) in enumerate(C2)],.6,((0,.8),(1.5,.5),(2.5,.5),(3,.8))); drums(8,32,.8,.8,.8,.6)
    for t,k,i in ev('snap'): put(latch(),t,1.05,0,.35); put(boom(),t,.25,0,.3); yes(t+.06,['C6','G5','A5','F5','A5','G5','C6'][i],['F6','C6','D6','Bb5','C6','E6','F6'][i])
    for t,k,i in ev('swipe'): put(whoosh(.45),t-.02,.45,.4)
    pads([(32,10,'C3 G3 Bb3 D4 F4')],.5,1100)
    for t,k,i in ev('reel'): put(att(bp(noi(.04),1500,5200)*np.exp(-tt(.04)*130),.001)*.8,t,.55,.15*(-1)**i,.12); put(mar(m(nt(['C5','E5','G5','Bb5'][i%4])),.2),t,.2,.3*(-1)**i)
    for i in range(10): put(kick(),B(32+i),.55)
    put(riser(1.6),21.5,.5)
    S4=[(42,4,'D3 A3 D4 F4','D2'),(46,4,'Bb2 F3 Bb3 D4','Bb1'),(50,2,'F2 C3 A3 C4','F1'),(52,4,'G2 D3 Bb3 D4','G1'),(56,4,'C3 G3 C4 E4','C2'),(60,2,'F2 C3 A3 C4','F1')]; pads([(a,d,c) for a,d,c,_ in S4],.75,1400); bs([(a,d,r) for a,d,_,r in S4],.5,((0,1.6),(2,1.6)))
    for i in range(10): put(step(),B(42+i),.55 if i<3 or i%2 else .3,.35*(-1)**i,.25); 
    for i in range(3,10,2): put(clunk(),B(42+i),.16,-.35,.2)
    mel([(42.5,'F5'),(44,'E5'),(46,'D5'),(47,'F5'),(48,'Bb5'),(49.5,'A5'),(50.5,'C6')],piano,.45,.55); arp([(52,4,'G2 D3 Bb3 D4'),(56,4,'C3 G3 C4 E4'),(60,2,'F2 C3 A3 C4')],pizz,.45,1)
    for t,k,i in ev('emg'): [put(att(np.sin(2*np.pi*(900+300*(j%3))*tt(.05))*np.exp(-tt(.05)*50),.002)*.5,t+j*.11,.3,-.4+j*.06,.3) for j in range(14)]
    for t,k,i in ev('servo'): put(servo(.75,190,330),t,.5,.2,.2)
    for t,k,i in ev('glass'): put(glass(),t,.7,.3,.5)
    put(servo(.6,330,190),33.2,.3,.2,.2); mel([(58,'G5'),(59,'E5'),(60,'F5'),(61,'A5')],bell,.3)
    S5=[(62,'F2 C3 A3 C4','F1'),(66,'G2 D3 Bb3 D4','G1'),(70,'Bb2 F3 Bb3 D4','Bb1'),(74,'C3 G3 Bb3 E4','C2'),(78,'F2 C3 A3 C4','F1')]; pads([(a,4,c) for a,c,_ in S5],.45,1200); bs([(a,4,r) for a,_,r in S5],.58,((0,.6),(1,.6),(2,.6),(3,.6)))
    for a,c,_ in S5:
        for i in range(4): [put(pizz(m(q+12)),B(a+i+.5),.24,(j-1.5)*.3) for j,q in enumerate(chord(c))]; put(tap(),B(a+i/2),.25,.4); put(tap(),B(a+i/2+.25),.13,-.4)
    drums(62,82,.6,.5,.4,0)
    for t,k,i in ev('card'): put(whoosh(.3,0),t+.02,.2)
    for t,k,i in ev('yes'): yes(t,'A5','F6')
    for t,k,i in ev('no'): put(buzz(),t,.8,0,.2)
    S6=[(82,4,'Bb2 F3 Bb3 D4','Bb1'),(86,4,'C3 G3 C4 E4','C2'),(90,4,'D3 A3 D4 F4','D2')]; pads([(a,d,c) for a,d,c,_ in S6],.8,1600); arp([(a,d,c) for a,d,c,_ in S6],mar,.4,1); bs([(a,d,r) for a,d,_,r in S6],.55); drums(84,94,.6,.6,.3,.4)
    for t,k,i in ev('node'): yes(t,['F5','A5','C6','D6'][i],['Bb5','D6','F6','A6'][i]); put(latch(),t,.3)
    pads([(94,2,'Bb2 F3 Bb3 D4'),(96,2,'C3 G3 C4 E4'),(98,6.6,'F2 C3 F3 A3 C4 G4')],.9,1600); mel([(94,'D6'),(95,'F6'),(96,'E6'),(97,'G6'),(98,'A6'),(98.5,'C7')],bell,.34); mel([(98,'F3'),(98,'C4'),(98.05,'F4'),(98.1,'A4'),(98.15,'C5')],piano,.6); bs([(94,2,'Bb1'),(96,2,'C2'),(98,4,'F1')],.55,((0,1.8),))
    for i in range(10): put(step(),B(94+i),.3,.35*(-1)**i,.25)
# yankı ve kapanış
irn=int(1.9*SR); t=np.arange(irn)/SR; ir=np.stack([lp(rng.standard_normal(irn),5200)*np.exp(-t*3.6) for _ in (0,1)],1); ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum(0)); rv=np.stack([fftconvolve(hp(wet[:,i],180),ir[:,i])[:N] for i in (0,1)],1)
x=dry+rv*.95; x=np.stack([hp(x[:,i],32) for i in (0,1)],1); x=np.stack([x[:,i]-.36*lp(x[:,i],125)+.6*hp(x[:,i],2400) for i in (0,1)],1); x*=.72/np.percentile(np.abs(x),99.7); x=np.tanh(x)
D=int(DUR*SR); x=x[:D]; f=int(1.0*SR); x[-f:]*=(np.cos(np.linspace(0,np.pi,f))[:,None]+1)/2; x[:200]*=np.linspace(0,1,200)[:,None]; x*=.80/np.abs(x).max()
wavfile.write(f'm{n}.wav',SR,(x*32767).astype(np.int16)); r=[round(20*np.log10(np.sqrt((x[int(a*SR):int((a+4)*SR)]**2).mean())+1e-9),1) for a in np.arange(0,DUR-4,4)]; print(n,DUR,'dB/4sn',r)
