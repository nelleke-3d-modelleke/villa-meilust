"""Villa Meilust (1905, D. de Mol en Key; gesloopt ca. 1992), Meilustweg 1, Bergen op Zoom - FreeCAD-model van de buitenkant, staat ca. 1910.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters. x = langs de voorgevel naar rechts, y = het huis in, z = 0 = maaiveld voor de veranda. Oorsprong = linkerhoek van de topgevel.
[F] teruggerekend uit foto's (lokaal/teruggerekend.py), [S] sloopfoto's ca. 1992, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Villa_Meilust'
for f_ in('gereedschap','bekleding','hulp','tableau'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
G1='1 Voorgevel'; G2='2 Zijgevels'; G3='3 Achtergevel'; G4='4 Muren'; G5='5 Dak'; G6='6 Veranda en balkon'; G7='7 Vensters en deuren'; G8='8 Terrein'; VI='Villa'
XB,XC,XD=5.76,11.46,15.44; YM,YT=.31,-2.06; XW,Y1,Y2=-1.04,5.21,10.70            # voorgevel [F]; zijvleugel links [F], diepte [F]
YS,YA_,XS=3.9,8.2,14.54                                                         # trappenhuis rechtsachter: terugsprong [S], maten [A]
ZH=11.29                                                                        # onderkant vakwerk
STEEN.update(vil=(208,208,9,9),vilk=(99.5,99.5,9,9),gz=(99.5,99.5,9,13),gzk=(99.5,99.5,9,13),gy=(99.5,99.5,9,14),gyk=(99.5,99.5,9,14),sc=(208,208,9,9),sck=(99.5,99.5,9,9)); FASE.update(vil=0,vilk=54.25,gz=0,gzk=0,gy=0,gyk=0,sc=0,sck=54.25)
for n_,kl in(('vil','villa'),('gz','tegelg'),('gy','tegely'),('sc','schv')): TINT[n_]=TINT[n_+'k']=[kl+str(i) for i in(0,1,2)]
TINT['pan']=['panr0','panr1','panr2']; RJ=lambda n:[(-2400+i*60.,-2400+(i+1)*60.,(n+'k',n)[i%2]) for i in range(420)]
tl=shapely.affinity.translate; UU=shapely.union_all
massa(VI,[(0,0),(XB,0),(XB,Y1+.1),(0,Y1+.1)],ZH+.1,G4,-.4); massa(VI,[(XW,Y1),(XB,Y1),(XB,Y2),(XW,Y2)],ZH+.1,G4,-.4); massa(VI,[(XB-.1,YM),(XC+.1,YM),(XC+.1,YA_),(XB-.1,YA_)],8.95,G4,-.4); massa(VI,[(XC,YT),(XD,YT),(XD,YS),(XC,YS)],10.75,G4,-.4); massa(VI,[(XC,YS-.1),(XS,YS-.1),(XS,YA_),(XC,YA_)],10.75,G4,-.4)
# ================================================================ openingen
def seg(w,h,s,o=0.):
    if s<=0: return sbox(-w/2-o,0,w/2+o,h+o)
    r=((w/2)**2+s*s)/(2*s); c=h-r; a=math.asin((w/2)/r); q=[((r+o)*math.sin(t),c+(r+o)*math.cos(t)) for t in np.linspace(a,-a,25)]; return Polygon([(-w/2-o,0),(w/2+o,0)]+([(w/2+o,q[0][1])] if o else [])+q+([(-w/2-o,q[-1][1])] if o else []))
def bogen(w,h,s,d,n,ex=.035):
    r=((w/2)**2+s*s)/(2*s); c=h-r; a=math.asin(min(1,w/2/r))+ex; e=4.5/r; q=[]
    for i in range(n): t0,t1=[-a+2*a*k/n for k in(i,i+1)]; q.append(Polygon([(R_*math.sin(t),c+R_*math.cos(t)) for R_,t in((r+3,t0+e),(r+3,t1-e),(r+d,t1-e),(r+d,t0+e))]))
    return q
def kant(w,h,s,zq,zw):
    """zijkanten: onder de tegelband blokken kunststeen, erboven geglazuurde groene steen, vertand [F]. zw = hoogte van de dorpel (mm) zodat de lagen aansluiten"""
    S,G=[],[]; z=0; i=0
    while z<zq-1:
        b=205 if i%3==1 else 105; z1=min(zq,z+240); S+=[sbox(e*(w/2) if e>0 else -w/2-b,z+2,w/2+b if e>0 else -w/2,z1-2) for e in(-1,1)]; z=z1; i+=1
    z=zq+180; i=0
    while z<h-s-60:
        b=217 if (i//3)%2 else 108.5; G+=[sbox(w/2 if e>0 else -w/2-b,z,w/2+b if e>0 else -w/2,z+60) for e in(-1,1)]; z+=60; i+=1
    I=[sbox(w/2+8 if e>0 else -w/2-130,h-s-62,w/2+130 if e>0 else -w/2-8,h-s+58) for e in(-1,1)] if s>0 else []
    return UU(S) if S else Polygon(),UU(G) if G else Polygon(),I
def glaswerk(w,h,s,zt,n,m,y=95,deur=0,kz='roomwit',rk='verfbruin',ty=130,rooster=(110,125)):
    """kozijn met tussendorpel op zt, n vleugels onder, m bovenlichten met glas in lood, wit boogveld van ty hoog boven de lichten"""
    O=seg(w,h,s); x=w/2-62; zo=0 if deur else 62; zb=h-s-(ty if s>0 else 60); on=sbox(-x,zo,x,zt-45); bo=[sbox(-x+2*x*i/m+(16 if i else 0),zt+45,-x+2*x*(i+1)/m-(16 if i<m-1 else 0),zb) for i in range(m)]; k=O.difference(UU([on]+bo))
    r=[('kozijn',comp([pp(k,y,y+110)]),kz)]; V_=[sbox(-x+2*x*i/n+(3 if i else 0),zo+(4 if deur else 0),-x+2*x*(i+1)/n-(3 if i<n-1 else 0),zt-47) for i in range(n)]; st=[];gl=[];pa=[]
    for v in V_:
        b=v.difference(v.buffer(-68,join_style=2)); x0,z0,x1,z1=v.bounds
        if deur:                                  # borstpaneel en hoog glas
            zp=deur; b=b.union(sbox(x0,zp-55,x1,zp+55)); pa+=[sbox(x0+60,z0+60,x1-60,zp-50)]; pn=[sbox(x0+95,z0+110,(x0+x1)/2-22,zp-95),sbox((x0+x1)/2+22,z0+110,x1-95,zp-95)]; b=b.union(UU([q.difference(q.buffer(-26,join_style=2)) for q in pn])); gl.append(sbox(x0+60,zp+50,x1-60,z1-60)); zb2=z1-400; b=b.union(sbox(x0,zb2-20,x1,zb2+20)).union(UU([sbox(x0+(x1-x0)*i/3-9,zb2,x0+(x1-x0)*i/3+9,z1) for i in(1,2)]))
        else: gl.append(v.buffer(-60,join_style=2))
        st.append(b)
    r.append(('vleugels',comp([pp(q,y+25,y+78) for q in st]),rk)); r.append(('glas',comp([pp(q,y+48,y+53) for q in gl]),'glas'))
    if pa: r.append(('panelen',comp([pp(q,y+45,y+65) for q in pa]),rk))
    L=[];gr=[];ge=[]
    for b in bo:                                  # glas in lood: ruitjes met een ruit in het midden
        x0,z0,x1,z1=b.bounds; r_=b.difference(b.buffer(-24,join_style=2)); st2=pp(r_,y+30,y+75); gr.append(st2); nx=max(2,round((x1-x0-48)/rooster[0])); nz=max(2,round((z1-z0-48)/rooster[1])); xm,zm=(x0+x1)/2,(z0+z1)/2; d=min(x1-x0,z1-z0)*.17; ru=Polygon([(xm-d,zm),(xm,zm-d*1.3),(xm+d,zm),(xm,zm+d*1.3)])
        li=UU([sbox(x0+24+(x1-x0-48)*i/nx-5,z0,x0+24+(x1-x0-48)*i/nx+5,z1) for i in range(1,nx)]+[sbox(x0,z0+24+(z1-z0-48)*i/nz-5,x1,z0+24+(z1-z0-48)*i/nz+5) for i in range(1,nz)]).intersection(b.buffer(-20,join_style=2)); L.append(comp([pp(li.difference(ru.buffer(1,join_style=2)),y+44,y+58),pp(ru.difference(ru.buffer(-9,join_style=2)),y+43,y+59)])); ge.append(pp(ru.buffer(-8,join_style=2),y+47,y+55))
    r+=[('bovenlicht - ramen',comp(gr),kz),('bovenlicht - glas',comp([pp(b.buffer(-20,join_style=2),y+49,y+53) for b in bo]),'glaslicht'),('bovenlicht - lood',comp(L),'loodraam'),('bovenlicht - ruiten',comp(ge),'tegely1')]
    if s>0 and ty>100:                            # boogveld met opgelegde boogrand
        T=O.intersection(sbox(-w,zb+40,w,h)).buffer(-38,join_style=2); r.append(('boogveld',pp(T.difference(T.buffer(-22,join_style=2)),y-14,y+5),kz)); r.append(('boogveld - noppen',comp([_tr(Part.makeSphere(15),schuif(q,y,zb+75)) for q in np.linspace(-w*.36,w*.36,7)]),kz))
    r.append(('kamer',pp(O.buffer(-8),338,344),'nacht')); return r
def omlijst(w,h,s,zq,zw,dorp=True,n=None):
    S,G,I=kant(w,h,s,zq,zw); r=[('zijblokken',comp([pp(S,-14,95)]+[pp(q,-16,60) for q in I]),'kunststeen')]
    if s>0: r.append(('boog',comp([pp(q,-14,60) for q in bogen(w,h,s,215,n or round((w+150)/68))]),'tegelg1'))
    if dorp: r.append(('dorpel',pp(sbox(-w/2-120,-120,w/2+120,0),-80,150),'kunststeen'))
    return r
def drieluik():                                   # breed venster met stenen tussenstijlen en 3 gebogen bovenlichten [F]
    w,h,s=2190,2640,270; O=seg(w,h,s); zt=1390; r_=((w/2)**2+s*s)/(2*s); r=omlijst(w,h,s,1290,5550,True,34); lic=[(-1095,-690),(-545,475),(645,1095)]; st=O.difference(UU([sbox(a,0,b,3e3) for a,b in lic])); r.append(('tussenstijlen',pp(st,-10,200),'kunststeen')); kz=[];vl_=[];gl=[];bl=[];ld=[];gw=[]
    for j,(a,b) in enumerate(lic):
        q=O.intersection(sbox(a,0,b,3e3)); x0,x1=a+52,b-52; on=sbox(x0,55,x1,zt-42); bo=q.buffer(-52,join_style=2).intersection(sbox(a,zt+42,b,3e3)); kz.append(pp(q.difference(on).difference(bo),95,205)); f=on.difference(on.buffer(-55,join_style=2)); f=f.union(sbox((x0+x1)/2-35,55,(x0+x1)/2+35,zt-42)) if j==1 else f; vl_.append(pp(f,120,170)); gl.append(pp(on,143,148)); bl.append(pp(bo,143,148)); g=bo.bounds
        nx=(3,8,3)[j]; L_=UU([sbox(g[0]+(g[2]-g[0])*i/nx-5,0,g[0]+(g[2]-g[0])*i/nx+5,3e3) for i in range(1,nx)]+[sbox(a,zt+42+i*150-5,b,zt+42+i*150+5) for i in range(1,8)]).intersection(bo); ld.append(pp(L_,138,152)); m=(2,2)[0]; gw.append(pp(bo.difference(bo.buffer(-24,join_style=2)).union(UU([sbox((x0+(x1-x0)*i/3)-14,0,(x0+(x1-x0)*i/3)+14,3e3) for i in((1,2) if j==1 else ())]).intersection(bo)),122,168))
    return r+[('kozijn',comp(kz+gw),'roomwit'),('vleugels',comp(vl_),'verfbruin'),('glas',comp(gl),'glas'),('bovenlicht - glas',comp(bl),'glaslicht'),('bovenlicht - lood',comp(ld),'loodraam'),('kamer',pp(O.buffer(-8),338,344),'nacht')]
def smal(w,h,zq=None):                            # trappenhuisvenster met stenen latei [S]
    O=sbox(-w/2,0,w/2,h); f=O.difference(O.buffer(-55,join_style=2)).union(sbox(-w/2,h*.68,w/2,h*.68+40)); return [('latei',pp(Polygon([(-w/2-60,h),(w/2+60,h),(w/2+60,h+150),(0,h+215),(-w/2-60,h+150)]),-20,150),'kunststeen'),('dorpel',pp(sbox(-w/2-50,-90,w/2+50,0),-60,150),'kunststeen'),('kozijn',pp(f,95,180),'roomwit'),('glas',pp(O,135,140),'glas'),('kamer',pp(O,338,344),'nacht')]
def toren2():                                     # venster in de rechter topgevel met latei en groen boogje [F]
    w,h=1050,1620; O=sbox(-w/2,0,w/2,h); q=O.buffer(-58,join_style=2); a,b,c,d=q.bounds; V_=[sbox(a,b,-22,h-470),sbox(22,b,c,h-470)]; bo=[sbox(a+(c-a)*i/4+10,h-430,a+(c-a)*(i+1)/4-10,d) for i in range(4)]
    bz=[(R_*math.cos(t),2030-90+R_*math.sin(t)*1.) for R_,t in((0,0),)]; bg=[Polygon([(R_*math.cos(t),1890+R_*.98*math.sin(t)) for R_,t in((512,t0+.012),(512,t1-.012),(700,t1-.009),(700,t0+.009))]) for t0,t1 in[(math.pi*i/26,math.pi*(i+1)/26) for i in range(26)]]
    return [('latei',pp(sbox(-w/2-115,h,w/2+115,h+190),-30,150),'kunststeen'),('dorpel',pp(sbox(-w/2-120,-110,w/2+120,0),-90,150),'kunststeen'),('boog',comp([pp(x,-14,60) for x in bg]),'tegelg1'),('kozijn',pp(O.difference(UU(V_+bo)),95,205),'roomwit'),('vleugels',comp([pp(v.difference(v.buffer(-48,join_style=2)),120,170) for v in V_]),'verfbruin'),('glas',pp(q,143,148),'glas'),('kamer',pp(O,338,344),'nacht')]
def zijdeur():                                    # ingang met zijlicht, geglazuurde stijlen en bovenlichten [S]
    w,h=1980,3180; O=sbox(-w/2,0,w/2,h); zt=2190; D=sbox(-930,0,170,h); L_=sbox(390,680,930,h); pm=O.difference(D).difference(L_); r=[('stijlen - kunststeen',pp(pm.union(sbox(-w/2-110,0,-w/2,zt)).union(sbox(w/2,560,w/2+110,zt)).union(sbox(w/2,900,w/2+210,1140)).union(sbox(w/2,1620,w/2+210,1860)).intersection(sbox(-3e3,560,3e3,zt)),-14,250),'kunststeen'),('stijlen - hardsteen',pp(pm.union(sbox(-w/2-110,0,-w/2,zt)).intersection(sbox(-3e3,0,220+170,560)),-20,250),'hardsteen')]
    gg=pm.union(sbox(-w/2-110,zt,-w/2,h)).union(sbox(w/2,zt,w/2+110,h)).intersection(sbox(-3e3,zt,3e3,h)); r.append(('stijlen - groen glazuur',comp([pp(gg.intersection(sbox(-3e3,zt+i*60+4,3e3,zt+i*60+56)),-14,200) for i in range(17)]),'tegelg1')); r.append(('borstwering zijlicht',pp(sbox(390,0,930,560),0,200),'villa1')); r.append(('dorpels',comp([pp(sbox(340,560,990,680),-70,200),pp(sbox(-1000,-90,1000,0),-320,250)]),'kunststeen'))
    dl=sbox(-870,10,110,zt-60); kz=UU([D.difference(sbox(-870,0,110,zt-60)).difference(sbox(-870,zt+30,110,h-60)),L_.difference(sbox(440,730,880,zt-60)).difference(sbox(440,zt+30,880,h-60))]); r.append(('kozijn',pp(kz,60,170),'roomwit')); ru=UU([sbox(-870+130+i*245,1420+j*310,-870+130+i*245+230,1420+j*310+295) for i in range(3) for j in range(2)]); pn=[sbox(-870+130+i*375,130+j*415,-870+130+i*375+345,130+j*415+385) for i in range(2) for j in range(3)]
    r.append(('deur',comp([pp(dl.difference(ru).difference(UU(pn)),90,130)]+[pp(q,112,130) for q in pn]+[pp(q.buffer(-45,join_style=2).difference(q.buffer(-75,join_style=2)),98,114) for q in pn]),'verfbruin')); r.append(('glas',comp([pp(ru,108,113),pp(sbox(440,730,880,zt-60),108,113)]),'glas')); r.append(('bovenlicht - glas',comp([pp(sbox(-870,zt+30,110,h-60),108,113),pp(sbox(440,zt+30,880,h-60),108,113)]),'glaslicht')); r.append(('bovenlicht - lood',comp([pp(UU([sbox(x-5,zt+30,x+5,h-60) for x in list(np.linspace(-870,110,9)[1:-1])+list(np.linspace(440,880,5)[1:-1])]+[sbox(a,z-5,b,z+5) for a,b in((-870,110),(440,880)) for z in np.linspace(zt+30,h-60,8)[1:-1]]),104,118)]),'loodraam')); r.append(('kruk',comp([Part.makeSphere(28,V(60,62,1120)),buis((60,62,1120),(60,100,1120),11)]),'goud')); r.append(('kamer',pp(O,338,344),'nacht')); return r
def fz(w,h,s,z,**k): return lambda:omlijst(w,h,s,k.pop('zq'),z,not k.get('deur'))+glaswerk(w,h,s,k.pop('zt'),k.pop('n'),k.pop('m'),**k)
SRT={'W1':(1340,2990,270,1510,fz(1340,2990,270,1130,zq=1510,zt=1580,n=2,m=3)),'D1':(1310,3640,270,2170,fz(1310,3640,270,470,zq=2170,zt=2240,n=2,m=3,deur=900)),'T1':(1320,2970,280,1510,fz(1320,2970,280,1130,zq=1510,zt=1580,n=2,m=3)),
 'M1':(1340,3240,290,2010,fz(1340,3240,290,4830,zq=2010,zt=2110,n=2,m=3,deur=700,y=110)),'Z1':(800,3000,180,1540,fz(800,3000,180,1100,zq=1540,zt=1610,n=1,m=2,ty=100)),'DL':(2190,2640,270,1290,drieluik),'T2':(1050,1620,0,0,toren2),'S1':(420,1750,0,0,lambda:smal(420,1750)),'ZD':(1980,3180,0,0,zijdeur),
 'A1':(1100,2990,220,1510,fz(1100,2990,220,1130,zq=1510,zt=1580,n=2,m=2)),'A2':(1100,2640,220,1290,fz(1100,2640,220,5550,zq=1290,zt=1390,n=2,m=2)),'A3':(1000,1800,180,0,fz(1000,1800,180,9150,zq=0,zt=1180,n=2,m=2)),'AD':(1100,3640,220,2170,fz(1100,3640,220,470,zq=2170,zt=2240,n=1,m=2,deur=900))}
RM={}; NIS=[]
def nis(M,u,z,w,h,s,d=95,vloer=True): NIS.append((M,u*1000,z*1000,w*1000,h*1000,s*1000,d,vloer))
BAND=(2640,6840)
def wand(M,P,ops,groep,vrij=(),band=BAND):
    """gevelvlak P (mm) met openingen ops=[(u,z,type)] in m, tegelbanden groen-geel van 3 lagen op de hoogten in band"""
    g=list(vrij); gr=[]
    for u,z,ty in ops:
        w,h,s,zq,_=SRT[ty]; u,z=u*1000,z*1000; O=seg(w,h,s); GAT.setdefault(VI,[]).append(_tr(pp(tl(O.buffer(2),u,z),-300,345),M)); RM.setdefault(ty,[]).append(M*schuif(u,0,z)); f=[O]
        if s>0: S,G,I=kant(w,h,s,zq,z); f+=[S,G,sbox(-w/2-120,-120,w/2+120,0)]+I+[UU(bogen(w,h,s,215,round((w+150)/68))).convex_hull.difference(sbox(-9e3,-9e3,9e3,h-s-60)).union(O)]; gr.append(tl(G,u,z))
        elif ty=='T2': f+=[sbox(-w/2-115,h,w/2+115,h+190),sbox(-w/2-120,-110,w/2+120,0),shapely.Point(0,1890).buffer(702,64).difference(shapely.Point(0,1890).buffer(510,64)).intersection(sbox(-9e3,1890,9e3,9e3))]
        elif ty=='S1': f+=[Polygon([(-w/2-60,h),(w/2+60,h),(w/2+60,h+150),(0,h+215),(-w/2-60,h+150)]),sbox(-w/2-50,-90,w/2+50,0)]
        elif ty=='ZD': f+=[sbox(-w/2-110,0,w/2+110,h),sbox(w/2,900,w/2+210,1140),sbox(w/2,1620,w/2+210,1860),sbox(-1000,-90,1000,0)]
        g.append(tl(UU(f),u,z))
    for M_,u,z,w,h,s,d,vl_ in NIS:
        if M_ is M:
            O=tl(seg(w,h,s),u,z); g+=[O,UU([tl(q,u,z) for q in bogen(w,h,s,108,round(w/62),.06)]).convex_hull.difference(sbox(-9e3,-9e3,9e3,z+h-s-30))]; GAT[VI].append(_tr(pp(O,-200,d+9),M)); R_=O
            bn=UU([sbox(-1e5,b,1e5,b+180) for b in band]); bekleed(assen(M*schuif(0,d,0)),O.difference(bn),RJ('vil'),groep); tegelband(M*schuif(0,d,0),O,groep,band); im=[sbox(e*w/2-(130 if e<0 else 0),h-s-75,e*w/2+(130 if e>0 else 0),h-s+45) for e in(-1,1)]; g+=[tl(q,u,z) for q in im]
            zet('Nis %d - boog'%(len(OB)),_tr(comp([pp(tl(q,u,z),-14,d) for q in bogen(w,h,s,108,round(w/62),.06)]),M),groep,'tegelg1'); zet('Nis %d - aanzetstenen'%(len(OB)),_tr(comp([pp(tl(q,u,z),-18,60) for q in im]),M),groep,'kunststeen')
    vry=P.difference(UU(g)) if g else P; bn=UU([sbox(-1e5,b,1e5,b+180) for b in band]) if band else Polygon(); bekleed(assen(M),vry.difference(bn),RJ('vil'),groep)
    if gr: bekleed(assen(M),UU(gr).intersection(P),RJ('gz'),groep)
    tegelband(M,vry,groep,band)
def tegelband(M,P,groep,band):
    for b in band:
        q=P.intersection(sbox(-1e5,b,1e5,b+180))
        if q.is_empty: continue
        x0,_,x1,_=q.bounds; k=UU([sbox(i*217.,b+60,i*217.+108.5,b+120) for i in range(int(x0//217)-1,int(x1//217)+2)]); bekleed(assen(M),q.difference(k),RJ('gz'),groep); bekleed(assen(M),q.intersection(k),RJ('gy'),groep)
BL={}                                             # waterlijsten van kunststeen
def lijst(M,u0,u1,z,h=.10,d=.075,kl='kunststeen',gr=G1): a=z*1000; BL.setdefault((gr,kl),[]).append(_tr(profiel([(10,a-h*500),(-d*1000*.45,a-h*500),(-d*1000,a-h*150),(-d*1000,a+h*250),(-18,a+h*500),(10,a+h*500)],u0*1000,u1*1000),M))
PL=.53
def plint(M,u0,u1,gr): lijst(M,u0,u1,PL,.12,.07,'hardsteen',gr)
# ================================================================ 1. linker topgevel [F]
MA=vlak((0,0),(XB,0))[0]; nis(MA,.93,8.62,.96,2.17,.28); nis(MA,4.84,8.62,.96,2.13,.28)
DZ=lambda x:15.10-.939*abs(x-2.88)                # dakvlak boven de voorgevel; wolfseind op 14.18
gv=Polygon([(0,-60),(XB*1000,-60),(XB*1000,DZ(XB)*1000-190)]+[(x*1000,min(DZ(x),14.18)*1000-190) for x in np.linspace(XB,0,41)[1:-1]]+[(0,DZ(0)*1000-190)])
tab=sbox(2260,4500,3390,5290); wand(MA,gv,[(1.75,1.13,'W1'),(4.025,.47,'D1'),(2.79,5.55,'DL')],G1,[tab,sbox(1800,8560,3720,11290),sbox(2420,12430,3370,13920)])
MAS[VI][1].append(_tr(pp(gv.intersection(sbox(-1,ZH*1000,9e3,2e4)),2,350),MA)); GAT[VI].append(_tr(pp(sbox(2480,12500,3310,13850),-100,300),MA))
for a,b,z in((-.07,2.26,4.73),(3.39,XB,4.73),(-.07,1.5,8.55),(4.27,XB,8.55)): lijst(MA,a,b,z)
plint(MA,-.07,3.3,G1); plint(MA,4.74,XB,G1)
# tegeltableau MEILUST
cel,donk=tableau(); PT=MA*schuif(2825,0,4905); ti=sbox(2375,4605,3275,5205); zet('Tableau - omlijsting',_tr(comp([pp(tab.difference(ti),-45,40),pp(sbox(2230,4480,3420,4560),-90,40)]),MA),G1,'kunststeen')
zet('Tableau - voegen',_tr(pp(ti,-12,30),MA),G1,'grijssteen'); zet('Tableau - tegels',_tr(comp([pp(q,-18,-10) for q in cel]),PT),G1,'tableau'); zet('Tableau - letters en rand',_tr(comp([pp(g,-22,-17) for q in donk for g in getattr(q,'geoms',[q]) if g.geom_type=='Polygon' and g.area>4]),PT),G1,'tableaudonker')
# vakwerk
VK=G1+'/Vakwerk'; ps=(.65,1.28,1.90,3.86,4.48,5.11); top=lambda x:min(DZ(x),14.18)-.33; b=[sbox(-20,ZH*1000-20,XB*1000+20,ZH*1000+130)]+[sbox(x*1000-55,ZH*1000,x*1000+55,top(x)*1000) for x in ps]+[sbox(x*1000-55,ZH*1000,x*1000+55,13850) for x in(2.45,3.34)]
xr_=[x for x in np.linspace(0,XB,400) if DZ(x)-.33>12.53]; b.append(sbox(xr_[0]*1000,12410,xr_[-1]*1000,12530)); b+=[shapely.LineString([(2500,ZH*1000+130),(3290,12410)]).buffer(48,cap_style=2),shapely.LineString([(3290,ZH*1000+130),(2500,12410)]).buffer(48,cap_style=2)]; b.append(sbox(2400,13830,3390,13900))
B_=UU(b).difference(sbox(2505,12530,3285,13830)); zet('Vakwerk',_tr(comp([pp(B_,-62,20)]+[box(x*1000-50,x*1000+50,-105,0,ZH*1000-130,ZH*1000-20) for x in(.05,*ps,XB-.05)]),MA),VK,'roomwit')
q=sbox(2505,12530,3285,13830); za=13290; vs=[sbox(2505,12530,2892,za-25),sbox(2898,12530,3285,za-25)]; lt=UU([sbox(2505+780*i/5-9,za+25,2505+780*i/5+9,13830) for i in range(1,5)]+[sbox(2505,za+295,3285,za+313)]); zet('Zoldervenster - kozijn',_tr(comp([pp(q.difference(q.buffer(-28,join_style=2)).union(sbox(2505,za-25,3285,za+25)).union(lt.intersection(q)),0,70)]+[pp(v.difference(v.buffer(-46,join_style=2)),10,55) for v in vs]),MA),VK,'roomwit'); zet('Zoldervenster - glas',_tr(pp(q,30,35),MA),VK,'glas'); zet('Zoldervenster - kamer',_tr(pp(q,290,296),MA),VK,'nacht')
def korbeel(x,z,l=330,h=620,b_=90):               # gebogen klos onder de overstek
    t=np.linspace(0,math.pi/2,13); a=[(-20-l*(1-math.cos(s)),z-h+h*math.sin(s)) for s in t]; c=[(-20-(l-70)*(1-math.cos(s))*1.,z-h+(h-0)*math.sin(s)) for s in t]; p=[(0,z-h-60)]+[(y,z_) for y,z_ in a]+[(-l-20,z+60),(-l+60,z+60)]+[(min(0,y+95+40*i/12),max(z-h-60,z_-20)) for i,(y,z_) in enumerate(a[::-1])]; P=Polygon(p).buffer(0); P=max(getattr(P,'geoms',[P]),key=lambda g:g.area); return profiel(list(P.exterior.coords)[:-1],x-b_/2,x+b_/2)
zet('Vakwerk - korbelen',_tr(comp([korbeel(x*1000,(top(x)+.10)*1000) for x in(.05,*ps,XB-.05)]),MA),VK,'roomwit')
def windveer(M,pts,nm,gr,d=.34,y0=-400,y1=-345):  # pts = daklijn van links naar rechts (m)
    L_=shapely.LineString([(x*1000,z*1000) for x,z in pts]); P=UU([tl(L_.buffer(d*500,join_style=2,cap_style=2),0,-d*500)]); f=lambda e:[(x*1000,z*1000+e) for x,z in pts]
    def rand(e0,e1): 
        a=shapely.LineString(f(0)).parallel_offset(e0,'right',join_style=2) if e0 else shapely.LineString(f(0)); b_=shapely.LineString(f(0)).parallel_offset(e1,'right',join_style=2); A_=list(a.coords); B2=list(b_.coords); A_=A_ if A_[0][0]<A_[-1][0] else A_[::-1]; B2=B2 if B2[0][0]<B2[-1][0] else B2[::-1]; return Polygon(A_+B2[::-1]).buffer(0)
    zet(nm,_tr(comp([pp(rand(0,d*1000),y0,y1),pp(rand(-12,85),y0-28,y1),pp(rand(d*1000-55,d*1000),y0-14,y1)]),M),gr,'roomwit')
ov=lambda f,x0,x1,zt:[(x0,f(x0))]+([((zt-f(x0))/((f(x1)-f(x0)) or 1),zt)] if 0 else [])+[(x1,f(x1))]
xk=2.88-(15.10-14.18)/.939; windveer(MA,[(-.45,DZ(-.45)),(xk,14.18),(XB-xk,14.18),(XB+.45,DZ(XB+.45))],'Windveren topgevel',VK)
# erker [F]
EK=G1+'/Erker'; ex0,ex1,ey=1820,3700,-730; po=[(1820,1900),(2300,2370),(3150,3220),(3620,3700)]; dl=[box(a,b_,ey,ey+80,8640,10960) for a,b_ in po]+[box(ex0,ex1,ey-15,ey+85,9370,9440),box(ex0,ex1,ey-15,ey+85,10820,10960),box(ex0-30,ex1+30,ey-45,20,8590,8665)]
for x0,x1 in((ex0,ex0+80),(ex1-80,ex1)): dl+=[box(x0,x1,-90,0,8640,10960),box(x0-8,x1+8,ey+80,0,9370,9440),box(x0,x1,ey+80,0,10820,10960)]
dl+=[box(x,x+72,ey+15,ey+45,8660,9375) for x in np.arange(1905,3600,88)]+[box(x+18,x+48,y,y+72,8660,9375) for x in(ex0,ex1-62) for y in np.arange(ey+90,-90,88)]
dl+=[box(ex0-40,ex1+40,ey-60,0,10960,11010)]; zet('Erker - houtwerk',comp(dl),EK,'roomwit'); zet('Erker - borstwering',comp([box(ex0+40,ex1-40,ey+45,ey+60,8660,9375),box(ex0+50,ex0+65,ey+60,0,8660,9375),box(ex1-65,ex1-50,ey+60,0,8660,9375)]),EK,'kunststeen')
zr=[(1900,2300),(3220,3620)]; r_=[sbox(2370,9440,3150,10820)]+[sbox(a,9440,b_,10820) for a,b_ in zr]; f=[pp(q.difference(q.buffer(-45,join_style=2)),ey+20,ey+62) for q in r_]; ro=[pp(UU([sbox(a+(b_-a)*i/4-6,9440,a+(b_-a)*i/4+6,10820) for a,b_ in zr for i in(1,2,3)]+[sbox(a,z-6,b_,z+6) for a,b_ in zr for z in np.arange(9640,10800,197)]),ey+34,ey+48)]; zet('Erker - ramen',comp(f),EK,'roomwit'); zet('Erker - roeden',comp(ro+[box(x-7,x+7,y,y+12,9440,10820) for x in(ex0+40,ex1-40) for y in(-240,-400,-560)]+[box(x-7,x+7,ey+80,-90,z,z+12) for x in(ex0+40,ex1-40) for z in np.arange(9640,10800,197)]),EK,'loodraam'); zet('Erker - glas',comp([pp(q,ey+39,ey+43) for q in r_]+[box(x-2,x+2,ey+80,-90,9440,10820) for x in(ex0+40,ex1-40)]),EK,'glas'); zet('Erker - binnen',box(ex0+90,ex1-90,-25,-20,8700,10900),EK,'nacht'); zet('Erker - vloer',box(ex0+60,ex1-60,ey+60,0,9330,9345),EK,'eiken')
zet('Erker - dak',profiel([(ey-75,11010),(0,11010),(0,11250),(ey-75,11045)],ex0-50,ex1+50),EK,'dakzink'); zet('Erker - klossen',comp([korbeel(x,8570,480,520,110) for x in(1990,3530)]),EK,'roomwit')
zet('Erker - muurvlak',box(1830,3690,-6,3,8560,11290),EK,'villa1'); log('topgevel')
# ================================================================ middendeel [F], begane grond wit gepleisterd [S]
MM=vlak((XB,YM),(XC,YM))[0]; wand(MM,sbox(0,4780,(XC-XB)*1000,8500),[(7.36-XB,4.83,'M1'),(9.765-XB,4.83,'M1')],G1)
hx=lambda x:(x-XB)*1000; vo=[(6.82,1.13,1.03,2.95),(8.62,.55,1.40,3.53),(10.40,1.13,1.03,2.95)]; O3=[tl(seg(w*1000,h*1000,170 if w<1.2 else 260),hx(x),z*1000) for x,z,w,h in vo]; RG=[(tl(seg(w*1000,h*1000,170 if w<1.2 else 260),hx(x),z*1000),[tl(q,hx(x),z*1000) for q in bogen(w*1000,h*1000,170 if w<1.2 else 260,215,17 if w<1.2 else 23)]) for x,z,w,h in vo]; zet('Verandawand - bogen',_tr(comp([pp(q,-13,60) for _,l in RG for q in l]),MM),G6,'tegelg1')
vw=sbox(0,300,(XC-XB)*1000,4780).difference(UU(O3+[UU(l).convex_hull.difference(sbox(-9e3,-9e3,9e3,(z+h)*1000-(170 if w<1.2 else 260)-60)) for (x,z,w,h),(_,l) in zip(vo,RG)])); bekleed(assen(MM),vw.difference(sbox(-1e5,2640,1e5,2820)),RJ('vil'),G6); tegelband(MM,vw,G6,(2640,))
lk=lambda x:[pp(sbox(x-125,1150,x+125,2700).difference(UU([sbox(x-80,1230,x+80,1880),sbox(x-80,1950,x+80,2620)])),-60,-22)]+[box(x-80,x+80,-52,-30,z,z+22) for z in np.arange(1240,2600,45) if not 1865<z<1945]
zet('Verandavenster - luiken',_tr(comp(lk(hx(6.13))+lk(hx(7.51))),MM),G6,'roomwit')
for (x,z,w,h),O in zip(vo,O3):
    GAT[VI].append(_tr(pp(O.buffer(2),-300,345),MM)); nm='Veranda%s'%('deur' if w>1.2 else 'venster %.0f'%x); s=170 if w<1.2 else 260
    for q,sh,kl in glaswerk(w*1000,h*1000,s,1620 if w<1.2 else 2200,1 if w<1.2 else 2,2 if w<1.2 else 3,y=80,deur=0 if w<1.2 else 700,ty=120): zet(nm+' - '+q,_tr(sh,MM*schuif(hx(x),0,z*1000)),G6,kl)
    if w<1.2: zet(nm+' - dorpel',_tr(box(hx(x)-w*500-60,hx(x)+w*500+60,-70,120,z*1000-90,z*1000),MM),G6,'kunststeen')
CR=[(5,8440),(-35,8440),(-35,8560),(-70,8590),(-70,8640),(-95,8700),(-160,8810),(-260,8880),(-290,8890),(-290,8950),(5,8950)]; zet('Kroonlijst middendeel',_tr(profiel(CR,0,(XC-XB)*1000),MM),G1,'roomwit'); zet('Goot middendeel',_tr(comp([profiel([(-290,8900),(-400,8900),(-425,8960),(-425,9035),(-405,9035),(-400,8975),(-290,8975)],0,(XC-XB)*1000)]+[korbeel(hx(x),8890,300,400,75) for x in np.linspace(XB+.12,XC-.12,8)]),MM),G1,'roomwit')
log('middendeel')
# ================================================================ rechter deel met loggia [F]
MT=vlak((XC,YT),(XD,YT))[0]; W=(XD-XC)*1000; TX=13.45-XC; TZ=lambda u:13.62-1.13*abs(u-TX); gt=Polygon([(0,-60),(W,-60),(W,TZ(W/1000)*1000),(TX*1000,TZ(TX)*1000),(0,TZ(0)*1000)])
lu=(13.47-XC)*1000; LO=tl(seg(2820,3190,400),lu,4850); wand(MT,gt,[(13.305-XC,1.13,'T1'),(13.44-XC,9.13,'T2')],G1,[LO,UU([tl(q,lu,4850) for q in bogen(2820,3190,400,130,44,.03)]).convex_hull.difference(sbox(0,0,9e3,8020-400))],BAND+(10860,))
MAS[VI][1].append(_tr(pp(gt.intersection(sbox(-1,10600,9e3,2e4)),2,350),MT)); LG=G1+'/Loggia'
zet('Loggia - boog',_tr(comp([pp(tl(q,lu,4850),-14,110) for q in bogen(2820,3190,400,130,44,.03)]),MT),LG,'tegelg1')
bx=[(12.47,.70),(13.33,.72),(14.30,.80)]; A3=UU([tl(seg(w*1000,2540,230),(x-XC)*1000,4850) for x,w in bx]); GAT[VI]+=[_tr(pp(LO,-100,110),MT),_tr(pp(A3,50,400),MT),_tr(box(620,3400,340,1700,4850,7750),MT)]; bekleed(assen(MT*schuif(0,110,0)),LO.difference(A3).difference(UU([tl(UU(bogen(w*1000,2540,230,100,14,.05)).convex_hull,(x-XC)*1000,4850) for x,w in bx])).difference(sbox(0,0,9e3,7070)),RJ('vil'),LG)
zet('Loggia - boogjes',_tr(comp([pp(tl(q,(x-XC)*1000,4850),100,200) for x,w in bx for q in bogen(w*1000,2540,230,100,14,.05)]),MT),LG,'tegelg1'); zet('Loggia - wanden',_tr(comp([box(620,3400,1690,1700,4850,7750),box(620,630,350,1700,4850,7750),box(3390,3400,350,1700,4850,7750),box(620,3400,350,1700,7740,7750)]),MT),LG,'pleister'); zet('Loggia - vloer',_tr(box(620,3400,100,1700,4840,4870),MT),LG,'granito')
dq=sbox(760,4870,1560,7200); zet('Loggia - deur',_tr(comp([pp(dq.difference(dq.buffer(-70,join_style=2)).union(sbox(760,5700,1560,5790)).union(sbox(760,6700,1560,6760)).union(sbox(1120,4870,1200,6700)),1660,1700),pp(sbox(760,4870,1560,5700),1675,1690)]),MT),LG,'roomwit'); zet('Loggia - deurglas',_tr(pp(dq,1682,1688),MT),LG,'glas')
zu=[12.88,13.82,14.80]; zk=[(x-XC)*1000 for x in zu]; yz=205; zet('Loggia - zuilen',_tr(comp([Part.makeCylinder(103,56,V(x,yz,5760+i*60)) for x in zk for i in range(16)]),MT),LG,'tegelg2'); zet('Loggia - zuilen voeg',_tr(comp([Part.makeCylinder(98,970,V(x,yz,5755)) for x in zk]),MT),LG,'tegely0')
zet('Loggia - kapitelen',_tr(comp([Part.makeLoft([Part.makePolygon([V(x+e*a,yz+f_*a,z) for e,f_ in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]) for a,z in((112,6720),(118,6800),(150,6960),(150,7090))],True,True) for x in zk]+[Part.makeLoft([Part.makePolygon([V(x+e*a,yz+f_*a,z) for e,f_ in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]) for a,z in((150,5530),(150,5640),(112,5760))],True,True) for x in zk]),MT),LG,'kunststeen')
for k_,kl in((0,'tegelg0'),(1,'tegely0')): zet('Loggia - voetstukken %s'%('groen','geel')[k_],_tr(comp([box(x-112,x+112,yz-112,yz+112,4870+i*60+2,4870+i*60+58) for x in zk for i in range(11) if (i//2)%2==k_]),MT),LG,kl)
bp_=[x for x in np.arange(690,3340,117) if min(abs(x-k) for k in zk)>165]; zet('Loggia - balusters',_tr(comp([draai([(0,4880),(48,4880),(48,4920),(38,4935),(46,5000),(46,5330),(38,5400),(48,5415),(48,5450),(0,5450)]) if 0 else Part.makeCylinder(46,570,V(x,yz,4880)) for x in bp_]),MT),LG,'baluster'); zet('Loggia - bovenregel',_tr(comp([box(610,3410,yz-85,yz+85,5450,5530),box(560,3460,-60,300,4790,4868)]),MT),LG,'kunststeen')
lijst(MT,-.07,.56,4.78); lijst(MT,3.46,XD-XC+.07,4.78); lijst(MT,-.07,XD-XC+.07,8.55); plint(MT,-.07,XD-XC+.07,G1)
TK=G1+'/Topgevel rechts'; dk=[]; ca=math.atan(1.13)
for e in(-1,1):                                   # afdekking met tandjes, schouderstukken [F]
    f=lambda d,x:((TX+e*x)*1000,(TZ(TX)-1.13*x)*1000+d); xe=(TX if e<0 else W/1000-TX)+.16; dk+=[pp(Polygon([f(-10,0),f(120,0),f(120,xe),f(-10,xe)]).buffer(0),-75,400),pp(Polygon([f(110,0),f(165,0),f(165,xe+.03),f(110,xe+.03)]).buffer(0),-105,420)]
    dk+=[pp(Polygon([f(0,x),f(0,x+.24),((TX+e*(x+.02))*1000,f(0,x+.24)[1]-20)]).buffer(0),-22,40) for x in np.arange(.22,1.6,.36)]
    u0=0 if e<0 else W; P=Polygon([(u0-e*20,10380),(u0+e*20,10380),(u0+e*60,10500),(u0+e*230,10760),(u0+e*230,11420),(u0-e*250,TZ((u0-e*250)/1000)*1000+60),(u0-e*250,11000),(u0-e*150,10800)]).buffer(0); dk.append(pp(P,-70,390))
dk+=[pp(Polygon([(TX*1000-190,13560),(TX*1000+190,13560),(TX*1000+120,13800),(TX*1000-120,13800)]),-95,400)]+[_tr(Part.makeCylinder(270,430,V(TX*1000,-90,13990),V(0,1,0)),schuif(0,0,0)),Part.makeCylinder(150,480,V(TX*1000,-115,13990),V(0,1,0))]; zet('Topgevel rechts - natuursteen',_tr(comp(dk),MT),TK,'kunststeen')
x=TX*1000; zet('Topgevel rechts - sieranker',_tr(comp([box(x-55,x-25,-40,0,12800,13560),box(x+25,x+55,-40,0,12800,13560),box(x-95,x+95,-60,0,12720,12800),box(x-22,x+22,-40,0,11980,12720),pp(Polygon([(x-60,11980),(x+60,11980),(x,11780)]),-40,0)]),MT),TK,'ijzer'); log('rechter deel')
# ================================================================ 2. zijgevels
MW=vlak((0,Y1),(0,0))[0]; nis(MW,Y1-2.9,5.52,.95,2.7,.24); wand(MW,sbox(0,-60,Y1*1000,11500),[(Y1-2.85,1.10,'Z1')],G2)
MV1=vlak((XW,Y1),(0,Y1))[0]; wand(MV1,sbox(0,-60,-XW*1000,11500),[],G2)
MV2=vlak((XW,Y2),(XW,Y1))[0]; LV=Y2-Y1; YR=(Y1+Y2)/2; VZ=lambda y:15.10-.979*abs(y-YR); lv=lambda u:VZ(Y2-u); sp=(Y2-YR)*1000; pl_=sbox(sp-460,-60,sp+460,14860); gw=Polygon([(0,-60),(LV*1000,-60),(LV*1000,lv(LV)*1000-190),(sp,14910),(0,lv(0)*1000-190)]); wand(MV2,gw.difference(pl_),[],G2)
MP=vlak((XW-.11,YR+.46),(XW-.11,YR-.46))[0]; wand(MP,sbox(0,-60,920,14500),[],G2); zs=[]
for a,b in(((XW,YR+.46),(XW-.11,YR+.46)),((XW-.11,YR-.46),(XW,YR-.46))): bekleed(assen(vlak(a,b)[0]),sbox(0,-60,110,14400),RJ('vil'),G2)
massa(VI,[(XW-.107,YR-.457),(XW+.1,YR-.457),(XW+.1,YR+.457),(XW-.107,YR+.457)],14.45,G4,-.4); MAS[VI][1].append(_tr(pp(gw.intersection(sbox(-1,ZH*1000,9e3,2e4)),2,350),MV2))
ME=vlak((XB,Y1),(XB,Y2))[0]; wand(ME,Polygon([(0,8900),(LV*1000,8900),(LV*1000,lv(LV)*1000-190),(LV*500,14910),(0,lv(0)*1000-190)]).union(sbox((YA_-Y1)*1000,-60,LV*1000,8900)),[],G2); MAS[VI][1].append(_tr(pp(Polygon([(0,ZH*1000),(LV*1000,ZH*1000),(LV*1000,lv(0)*1000-190),(LV*500,14910),(0,lv(0)*1000-190)]),2,350),ME))
MEa=vlak((XB,0),(XB,Y1))[0]; wand(MEa,sbox(0,-60,YM*1000,11500).union(sbox(0,8900,Y1*1000,11500)),[],G2)
MTw=vlak((XC,YM),(XC,YT))[0]; TD=(YM-YT); wand(MTw,sbox(0,-60,TD*1000,11050),[],G2); MTw2=vlak((XC,YA_),(XC,YM))[0]; wand(MTw2,sbox(0,8900,(YA_-YM)*1000,11050),[],G2)
MO=vlak((XD,YT),(XD,YS))[0]; TO=YS-YT; wand(MO,sbox(0,-60,TO*1000,11050),[(1.55,1.13,'A1'),(4.3,1.13,'A1'),(1.55,5.55,'A2'),(4.3,5.55,'A2')],G2)                             # vensters oostkant [A]
MO2=vlak((XD,YS),(XS,YS))[0]; wand(MO2,sbox(0,-60,(XD-XS)*1000,11050),[],G2)
MS=vlak((XS,YS),(XS,YA_))[0]; LS=YA_-YS; SZ=lambda u:13.47-1.008*abs(u-LS/2); gs=Polygon([(0,-60),(LS*1000,-60),(LS*1000,SZ(LS)*1000-170),(LS*500,13300),(0,SZ(0)*1000-170)]); wand(MS,gs,[(1.35,.50,'ZD')],G2); nis(MS,0,0,0,0,0) if 0 else None; MAS[VI][1].append(_tr(pp(gs.intersection(sbox(-1,10500,9e3,2e4)),2,350),MS))
for M,a,b,g in((MW,0,Y1,G2),(MV1,-.07,-XW,G2),(MV2,-.0,LV+.07,G2),(MO,0,TO,G2),(MO2,0,XD-XS,G2),(MS,2.6,LS+.07,G2)):
    plint(M,a,b,g)
    for z in(4.73,8.55):
        if M is MV2: lijst(M,-.07,sp/1000-.46,z,gr=g); lijst(M,sp/1000+.46,LV+.07,z,gr=g)
        elif not(M is MS): lijst(M,a,b,z,gr=g)
lijst(MP,-.05,.97,4.73,gr=G2); lijst(MP,-.05,.97,8.55,gr=G2); lijst(MP,-.05,.97,PL,.12,.07,'hardsteen',G2); lijst(MTw,0,TD,8.55,gr=G2); lijst(MTw,0,TD,4.73,gr=G2); plint(MTw,0,TD,G2); lijst(MS,-.0,LS+.07,8.55,gr=G2); lijst(MEa,-.0,YM,4.73,gr=G2); lijst(ME,YA_-Y1,LV+.07,4.73,gr=G2); lijst(ME,YA_-Y1,LV+.07,8.55,gr=G2)
wv=lambda f,a,b,m:[(a,f(a)),(m,f(m)),(b,f(b))]
windveer(MV2,wv(lv,-.45,LV+.45,sp/1000),'Windveren zijvleugel west',G2); windveer(ME,wv(lambda u:lv(LV-u),-.45,LV+.45,LV/2),'Windveren zijvleugel oost',G2); windveer(MS,wv(SZ,-.45,LS+.45,LS/2),'Windveren trappenhuis',G2)
for M,us,f in((MV2,(.05,1.0,LV-1.0,LV-.05),lv),(ME,(.05,1.0,LV-1.0,LV-.05),lv),(MS,(.05,LS-.05),SZ)): zet('Korbelen %d'%len(OB),_tr(comp([korbeel(u*1000,(f(u)-.23)*1000) for u in us]),M),G2,'roomwit')
# luifel boven de zij-ingang [S]
LF=G2+'/Luifel'; u0,u1=.22,2.62; zl=3.72; q=[]; g_=[]
q+=[box(u0*1000,u1*1000,-900,-840,zl*1000,zl*1000+130)]+[_tr(profiel([(0,zl*1000+480),(0,zl*1000+410),(-900,zl*1000+70),(-900,zl*1000+140)],u*1000-22,u*1000+22),schuif(0,0,0)) for u in np.linspace(u0+.03,u1-.03,9)]+[box(u0*1000,u1*1000,-40,0,zl*1000+380,zl*1000+500)]
for u in(u0+.05,u1-.05):                          # gietijzeren consoles
    t=np.linspace(0,math.pi/2,15); a=[(-60-760*(1-math.cos(s)),zl*1000-800+800*math.sin(s)) for s in t]; P=shapely.LineString(a).buffer(28); P=P.union(sbox(-70,zl*1000-850,0,zl*1000+380)).union(sbox(-860,zl*1000-20,0,zl*1000+30)); P=P.union(UU([shapely.Point(-60-d_,zl*1000-d2).buffer(r).difference(shapely.Point(-60-d_,zl*1000-d2).buffer(r-20)) for d_,d2,r in((150,140,115),(350,110,85),(130,370,80),(500,85,55))])); P=max(getattr(P,'geoms',[P]),key=lambda g:g.area); fc=Part.Face([Part.makePolygon([V(u*1000-20,y,z) for y,z in c.coords]) for c in[P.exterior]+list(P.interiors)]); q.append(fc.extrude(V(40,0,0)))
zet('Luifel - frame',_tr(comp(q),MS),LF,'roomwit'); zet('Luifel - glas',_tr(profiel([(0,zl*1000+490),(-930,zl*1000+145),(-930,zl*1000+151),(0,zl*1000+496)],u0*1000,u1*1000),MS),LF,'glaslicht')
zet('Stoep zij-ingang',_tr(comp([box(150,2650,-1000,-300,-200,330),box(150,2650,-1300,-1000,-200,165),box(150,2650,-300,-12,-200,490)]),MS),G2,'hardsteen')
# ================================================================ 3. achtergevel, geen foto's behalve het trappenhuis [S][A]
MR=vlak((XS,YA_),(XB,YA_))[0]; LR=XS-XB; tr=[(.55+i*.62,z0+i*.36,'S1') for z0 in(2.95,6.35) for i in range(3)]; o=[(3.4,5.55,'A2'),(5.2,.47,'AD'),(5.2,5.55,'A2'),(7.3,1.13,'A1'),(7.3,5.55,'A2')]
wand(MR,sbox(0,-60,LR*1000,8900).union(sbox(0,8800,(XS-XC)*1000,11050)),tr+o,G3,band=(2640,))
MR2=vlak((XB,Y2),(XW,Y2))[0]; wand(MR2,sbox(0,-60,(XB-XW)*1000,11500),[(x,z,t) for x in(1.3,3.4,5.5) for z,t in((1.13,'A1'),(5.55,'A2'),(9.15,'A3'))],G3)
plint(MR,0,LR,G3); plint(MR2,-.07,XB-XW+.07,G3); lijst(MR,2.4,LR,4.73,gr=G3); lijst(MR2,-.07,XB-XW+.07,4.73,gr=G3); lijst(MR2,-.07,XB-XW+.07,8.55,gr=G3); zet('Stoep achterdeur',_tr(comp([box(4500,5900,-900,10,-200,460),box(4500,5900,-1200,-900,-200,230)]),MR),G3,'hardsteen')
zet('Kroonlijst achterzijde middendeel',_tr(comp([profiel(CR,(XS-XC)*1000,LR*1000),box((XS-XC)*1000,LR*1000,-330,0,8950,9050)]),MR),G3,'roomwit'); log('zij- en achtergevels')
NM=dict(W1='Venster begane grond links',D1='Tuindeuren topgevel',DL='Drielichtvenster verdieping',M1='Balkondeuren',T1='Venster begane grond rechts',T2='Venster tweede verdieping rechts',Z1='Venster zijgevel west',S1='Trappenhuisvenster',ZD='Zij-ingang',A1='Venster begane grond (aangenomen)',A2='Venster verdieping (aangenomen)',A3='Venster tweede verdieping (aangenomen)',AD='Achterdeur (aangenomen)')
for ty,m in RM.items():
    for q,s,kl in SRT[ty][4](): reeks('%s - %s'%(NM[ty],q),s,m,G7+'/'+NM[ty],kl)
for (g,kl),l in BL.items(): zet('Waterlijsten %s %s'%(g[2:],kl),comp(l),g,kl)
log('vensters')
# goten met geschulpte kroonlijst onder het dak [F]
def kroon(M,u0,u1,z,nm,gr,st=.68,schuin_=None):
    Z=z*1000; p=[(5,Z-690),(-30,Z-690),(-30,Z-590),(-70,Z-570),(-70,Z-530),(-110,Z-420),(-200,Z-260),(-300,Z-150),(-330,Z-130),(-330,Z-20),(5,Z-20)]; g=[(-300,Z-140),(-380,Z-140),(-425,Z-70),(-425,Z+5),(-400,Z+5),(-395,Z-60),(-300,Z-60)]; n=max(2,round((u1-u0)/st)); zet(nm,_tr(comp([profiel(p,u0*1000,u1*1000),profiel(g,u0*1000,u1*1000)]+[korbeel((u0+(u1-u0)*(i+.5)/n)*1000,Z-150,300,430,70) for i in range(n)]),M),gr,'roomwit')
kroon(MW,0,Y1+.335,12.03,'Kroonlijst west',G2); kroon(MV1,-.335,-XW-.38,12.03,'Kroonlijst zijvleugel voor',G2,.4); kroon(MEa,-.335,Y1,12.03,'Kroonlijst topgevel oost',G2); kroon(MR2,-.335,XB-XW+.335,12.03,'Kroonlijst achter',G3)
kroon(vlak((XC,YA_+.4),(XC,YT))[0],0,YA_-YT+.36,10.91,'Kroonlijst rechter deel west',G2,.8); kroon(MO,.0,TO+.335,10.91,'Kroonlijst rechter deel oost',G2,.8); kroon(MR,-.335,XS-XC+.39,10.91,'Kroonlijst trappenhuis achter',G3); kroon(MO2,-.38,.52,10.91,'Kroonlijst terugsprong',G2,.4)
# ================================================================ 5. daken
hoek=lambda *p:[(p[i],p[i+1]) for i in range(0,len(p),2)]
DL_=[('L',Polygon(hoek(-.39,-.38,XB+.39,-.38,XB+.39,YR,-.39,YR)),[(.939,0,12.03+.939*.39),(-.939,0,12.03+.939*(XB+.39)),(0,.95,14.18+.95*.38)]),
 ('V',sbox(XW-.38,Y1-.39,XB+.38,Y2+.39),[(0,.979,12.03-.979*(Y1-.39)),(0,-.979,12.03+.979*(Y2+.39))]),
 ('T',sbox(XC-.39,YT+.34,XD+.39,YS+.39).union(sbox(XC-.39,YT+.34,XS+.38,(YS+YA_)/2)),[(1.076,0,10.91-1.076*(XC-.39)),(-1.076,0,13.47+1.076*13.45)]),
 ('S',sbox(XC-.39,YS-.39,XS+.38,YA_+.39),[(0,1.008,10.91-1.008*(YS-.39)),(0,-1.008,10.91+1.008*(YA_+.39)),(1.076,0,10.91-1.076*(XC-.39))])]
VK_=[];HT_=lambda x,y,pl_:min(zv(p,(x,y)) for p in pl_)
for i,(n,P,pl2) in enumerate(DL_):
    for p in pl2:
        R_=P
        for q in pl2:
            if q is not p: R_=R_.intersection(hv(p,q))
        for j,(m,Q,ql) in enumerate(DL_):
            if j==i: continue
            dek=Q                                 # waar dak m hoger ligt
            for q in ql: dek=dek.intersection(hv((p[0],p[1],p[2]+(1e-6 if j<i else -1e-6)),q))
            R_=R_.difference(dek)
        for g in getattr(R_,'geoms',[R_]):
            if g.geom_type=='Polygon' and g.area>.03: VK_+=[(e_,p) for e_ in getattr(shapely.set_precision(g,.001),'geoms',[shapely.set_precision(g,.001)]) if e_.geom_type=='Polygon' and e_.area>.03]
SCHO=[(-.57,YR,.46,.80,16.75,2),(4.75,YR,.62,.80,16.35,2),(11.80,4.95,1.10,.66,14.10,3)]                                                # x, y, breedte, diepte, bovenkant, potten [F]
gat=[sbox(x-b/2,y-d/2,x+b/2,y+d/2) for x,y,b,d,_,_ in SCHO]; dk=[]
for g,p in VK_:
    n=V(-p[0],-p[1],1); n.normalize(); u=V(0,0,1).cross(n); u.normalize(); v=n.cross(u); h=g.difference(UU(gat)); x0,y0=min(g.exterior.coords[:-1],key=lambda c:zv(p,c)); o=V(x0*1000,y0*1000,zv(p,(x0,y0))*1000)
    pr=lambda c:((V(c[0]*1000,c[1]*1000,zv(p,c)*1000)-o).dot(u),(V(c[0]*1000,c[1]*1000,zv(p,c)*1000)-o).dot(v))
    for q in getattr(h,'geoms',[h]):
        if q.area<.02: continue
        golf((o,u,v,n),Polygon([pr(c) for c in q.exterior.coords],[[pr(c) for c in r.coords] for r in q.interiors]),G5+'/Pannen')
    dk.append(Part.Face(Part.makePolygon([V(x*1000,y*1000,zv(p,(x,y))*1000) for x,y in g.exterior.coords])).extrude(V(0,0,-130)))
zet('Dak - beschot',comp(dk),G5,'panr1'); yk=(15.10-14.18)/.95-.38; lij=[]
for a in range(len(VK_)):                         # vorsten op nokken en hoekkepers
    for b in range(a):
        s=VK_[a][0].buffer(.004).intersection(VK_[b][0].buffer(.004)); p,q=VK_[a][1],VK_[b][1]
        if s.is_empty or s.length<.8: continue
        mr=s.minimum_rotated_rectangle; c=list(mr.exterior.coords); e=sorted([(math.dist(c[i],c[i+1]),i) for i in range(4)])[-1]; i=e[1]; A_=((c[i][0]+c[(i+3)%4][0])/2,(c[i][1]+c[(i+3)%4][1])/2) if i<4 else None; k0=[(np.array(c[j])+np.array(c[(j+1)%4]))/2 for j in range(4)]; w=(i+1)%4; A_,B2=k0[(i+1)%4],k0[(i+3)%4]; m=(A_+B2)/2; dr=np.array([-(B2-A_)[1],(B2-A_)[0]]); dr=dr/np.linalg.norm(dr)*.05
        hh=[HT_(*(m+k*dr),dict((n_,l_) for n_,_,l_ in DL_)[nn]) for k in(-1,1) for nn in 'L']; zz=lambda t:max(HT_(*t,l_) for _,Q,l_ in DL_ if Q.buffer(.01).contains(shapely.Point(*t)))
        try: vex=zz(m)>max(zz(m+dr),zz(m-dr))-1e-4 and (zz(m+dr)+zz(m-dr))/2<zz(m)-.002
        except ValueError: continue
        if vex: lij.append(((*A_,zv(p,A_)),(*B2,zv(p,B2))))
zet('Vorsten',comp(sum([vorst(a,b) for a,b in lij],[])),G5,'panr1'); log('vorsten %d'%len(lij))
pt=(2.88,yk); zet('Pironnen',comp([buis((x*1000,y*1000,z*1000),(x*1000,y*1000,z*1000+h),16) for x,y,z,h in((2.88,yk,15.1,1650),)]+[Part.makeSphere(75,V(2880,yk*1000,15280)),Part.makeCone(110,30,160,V(2880,yk*1000,15120)),Part.makeSphere(38,V(2880,yk*1000,15900)),Part.makeSphere(30,V(2880,yk*1000,16300))]+[staaf((2880,yk*1000,16250),(2880+e*150,yk*1000,16600),20,8) for e in(-1,1)]),G5,'ijzer')
# mansarde middendeel met dakkapelletje [F] en plat dak [A]
YD0,YD1,ZD0,ZD1=YM-.40,1.10,8.99,10.86; k=math.hypot(YD1-YD0,ZD1-ZD0); n=V(0,-(ZD1-ZD0)/k,(YD1-YD0)/k); v=V(0,(YD1-YD0)/k,(ZD1-ZD0)/k); dx,dw=8.63,.63; fv=lambda z:(z-ZD0)/(ZD1-ZD0)*k*1000; zt_=10.62; kp=Polygon([((dx-XB-dw)*1000,fv(9.22)),((dx-XB+dw)*1000,fv(9.22)),((dx-XB+dw)*1000,fv(10.0)),((dx-XB)*1000,fv(zt_)),((dx-XB-dw)*1000,fv(10.0))])
golf((V(XB*1000,YD0*1000,ZD0*1000),V(1,0,0),v,n),sbox(0,0,(XC-XB)*1000,k*1000).difference(kp),G5+'/Pannen'); zet('Mansarde - beschot',_tr(profiel([(YD0*1000,ZD0*1000-10),(YD1*1000,ZD1*1000-10),(YD1*1000,8900),(YM*1000,8900)],XB*1000,XC*1000),schuif(0,0,0)),G5,'panr1')
massa(VI,[(XB,YD1),(XC,YD1),(XC,YA_-.02),(XB,YA_-.02)],10.30,G4,8.9); zet('Plat dak',box(XB*1000,XC*1000,YD1*1000-60,YA_*1000+40,10300,10420),G5,'dakzink'); zet('Mansarde - daklijst',comp([box(XB*1000,XC*1000,YD1*1000-130,YD1*1000+120,10820,10900),box(XB*1000,XC*1000,YD1*1000,YD1*1000+100,10300,10830)]),G5,'dakzink')
DA=G5+'/Dakkapel'; yv=.17*1000; X=dx*1000; f=Polygon([(X-590,9200),(X+590,9200),(X+590,10010),(X,10560),(X-590,10010)]); r_=[sbox(X-520,9290,X-20,10000),sbox(X+20,9290,X+520,10000)]; dv_=Polygon([(X-330,10090),(X+330,10090),(X,10410)]); zet('Dakkapel - voorkant',comp([pp(f.difference(UU(r_+[dv_])),yv,yv+90)]+[pp(q.difference(q.buffer(-45,join_style=2)).union(sbox((q.bounds[0]+q.bounds[2])/2-10,9290,(q.bounds[0]+q.bounds[2])/2+10,10000)),yv+25,yv+65) for q in r_]+[pp(sbox(X-660,9180,X+660,9240),yv-70,yv+60)]),DA,'roomwit'); zet('Dakkapel - glas',comp([pp(UU(r_+[dv_]),yv+40,yv+44)]),DA,'glas'); zet('Dakkapel - kamer',pp(f.buffer(-60,join_style=2),yv+400,yv+406),DA,'nacht')
wa=[];da=[]; yo=lambda z:(YD0+(z-ZD0)/(ZD1-ZD0)*(YD1-YD0))*1000
for e in(-1,1):
    xa=X+e*560; p_=[(yv+80,9200),(yv+80,10010),(yo(10.01),10010)]; wa.append(Part.Face(Part.makePolygon([V(xa,y,z) for y,z in p_+p_[:1]])).extrude(V(e*28,0,0)))
    a=V(X,yv-190,10640); b=V(X+e*740,yv-190,9960); c=V(X+e*740,yo(9.96),9960); d=V(X,yo(10.64),10640); F=Part.Face(Part.makePolygon([a,b,c,d,a])); nn=F.normalAt(0,0); da.append(F.extrude(nn*(40 if nn.z>0 else -40))); wa.append(pp(Polygon([(X,10660),(X+e*760,9960),(X+e*760,9830),(X,10520)]).buffer(0),yv-215,yv-165))
zet('Dakkapel - wangen en windveren',comp(wa),DA,'roomwit'); zet('Dakkapel - dakje',comp(da),DA,'panr1')
for i,(x,y,b,d,zt,m_) in enumerate(SCHO):         # schoorstenen
    h=[(x-b/2,y-d/2),(x+b/2,y-d/2),(x+b/2,y+d/2),(x-b/2,y+d/2)]; zl_=max(9.,zt-4.2); gn=G5+'/Schoorstenen'
    for j in range(4): M,L,_=vlak(h[j],h[(j+1)%4]); bekleed(assen(M),sbox(0,zl_*1000,L,(zt-.42)*1000),RJ('sc'),gn)
    r=lambda o,z0,z1:box((x-b/2-o)*1000,(x+b/2+o)*1000,(y-d/2-o)*1000,(y+d/2+o)*1000,z0*1000,z1*1000); zet('Schoorsteen %d - kern'%(i+1),r(-.003,zl_,zt-.42),gn,'voegv'); zet('Schoorsteen %d - kop'%(i+1),comp([r(.03,zt-.42,zt-.36),r(.06,zt-.355,zt-.30),r(.10,zt-.295,zt-.17),r(.05,zt-.165,zt-.06)]),gn,'schv1'); zet('Schoorsteen %d - dekplaat'%(i+1),r(.12,zt-.06,zt),gn,'kunststeen')
    zet('Schoorsteen %d - potten'%(i+1),comp([Part.makeCone(105,80,330,V((x-b/2+b*(q+.5)/m_)*1000,y*1000,zt*1000)) if b>=.6 else Part.makeCone(95,75,330,V(x*1000,(y-d/2+d*(q+.5)/m_)*1000,zt*1000)) for q in range(m_)]),gn,'panr0')
log('daken')
# regenpijpen
rp=lambda x,y,z,ux,uy,dz:[buis((x+ux*70,y+uy*70,-50),(x+ux*70,y+uy*70,z*1000-dz),45),buis((x+ux*70,y+uy*70,z*1000-dz),(x+ux*330,y+uy*330,z*1000-100),45)]+[Part.makeCylinder(56,70,V(x+ux*70,y+uy*70,q)) for q in range(1500,int(z*1000-dz),2100)]; zet('Regenpijpen',comp(rp(0,(Y1-.12)*1000,12.03,-1,0,700)+rp((XB-.17)*1000,0,4.75,0,-1,900)[:1]+rp(XD*1000,(YS-.2)*1000,10.91,1,0,700)+rp((XB-.2)*1000,Y2*1000,12.03,0,1,700)),G2,'roomwit')
# ================================================================ 6. veranda en balkon ca. 1910 [F]
XV,YV=5.46,-2.02; ZV=.50; px=[5.50,7.46,9.42,11.38]; q=[]
zet('Veranda - vloer',comp([box(XV*1000-40,XC*1000,YV*1000-60,YM*1000,380,ZV*1000)]),G6,'granito'); zet('Veranda - rand',comp([box(XV*1000-20,XC*1000,YV*1000-40,YM*1000-10,-200,385)]),G6,'kunststeen')
zet('Veranda - treden',comp([box(8.35*1000,10.55*1000,(YV-.06-.32*(2-i))*1000,(YV-.06-.32*(1-i))*1000,-200,165*(i+1)) for i in(0,1)]),G6,'hardsteen')
blk=lambda x,y,a=135:[Part.makeLoft([Part.makePolygon([V(x+e*s,y+f*s,z) for e,f in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]) for s,z in((a+30,ZV*1000-450),(a+30,ZV*1000+60),(a,ZV*1000+110),(a,ZV*1000+190),(a-45,ZV*1000+230))],True,True)]
zet('Veranda - neuten',comp(sum([blk(x*1000,(YV+.05)*1000) for x in px],[])+blk(px[0]*1000,-90)),G6,'kunststeen'); zb0,zb1=4490,4800; yp=(YV+.05)*1000
def stijl(x,y,z0=720,z1=zb0): return [box(x-58,x+58,y-58,y+58,z0,z1)]+[box(x-s-9+(-4 if s<0 else 4),x-s+9+(-4 if s<0 else 4),y-68,y-56,z0+60,z1-1200) for s in(-34,34)]
zet('Veranda - stijlen',comp(sum([stijl(x*1000,yp) for x in px],[])+stijl(px[0]*1000,-65)),G6,'roomwit')
zet('Veranda - balklaag',comp([box(XV*1000-30,XC*1000,yp-85,yp+85,zb0,zb0+190),box(XV*1000-60,XC*1000,yp-125,yp+90,zb0+190,zb0+230),box(XV*1000-30,XV*1000+110,yp+85,-5,zb0,zb0+190),box(XV*1000-60,XV*1000+110,yp+90,-5,zb0+190,zb0+230)]),G6,'roomwit'); zet('Balkon - vloer',comp([box(XV*1000-95,XC*1000,yp-165,-5,zb0+230,zb1),box(XB*1000,XC*1000,-5,YM*1000-5,zb0+230,zb1)]),G6,'kunststeen'); zet('Veranda - plafond',box(XV*1000+60,XC*1000,yp+80,YM*1000-20,zb0+140,zb0+160),G6,'pleister')
def spin(b):
    """waaier van gebogen latten in een veld van breedte b, u=0 in het midden, z=0 onderkant balk; onderrand golvend, met schoren naar de stijlen [F]"""
    h=b/2; on=lambda t:-.965-.175*math.cos(math.pi*min(1,abs(t)/.80))+(.0 if abs(t)<.8 else -.50*(abs(t)-.8)); S=[]; r=[(t*h,on(t)*1000) for t in np.linspace(-1,1,61)]; S.append((shapely.LineString(r).buffer(33,cap_style=2),55)); Lt=[]
    for k in range(-4,5):                         # staande latten, buiten steeds krommer
        a=k/4.; x0=a*h*.70; x1=a*h*(1.0 if abs(k)==4 else .88); z1=-.76*1000 if abs(k)==4 else on(a*.88)*1000; q=[(x0+(x1-x0)*s**2.4,z1*s) for s in np.linspace(0,1,16)]; Lt.append(q); S.append((shapely.LineString(q).buffer(13,cap_style=2),30))
    for k in range(8):                            # dwarslatjes, verspringend
        for s in((.30,.62,.90) if k%2==0 else (.16,.46,.76)):
            f=lambda q:(np.interp(s*15,range(16),[c[0] for c in q]),np.interp(s*15,range(16),[c[1] for c in q])); a,c=f(Lt[k]),f(Lt[k+1])
            S.append((shapely.LineString([a,c]).buffer(12),28))
    for e in(-1,1): S.append((shapely.LineString([(e*h*.79,on(.79)*1000-20),(e*h*.90,on(.79)*1000-110),(e*h,-1230)]).buffer(28,cap_style=2),50)); S.append((shapely.Polygon([(e*h,0),(e*h*.84,0),(e*h*.80,-120),(e*h*.86,-330),(e*h,-560)]).buffer(0),24))
    return comp([pp(P.intersection(sbox(-h,-1.4e3,h,0)),-t,t) for P,t in S])
for i in range(3): a,b=px[i]*1000+58,px[i+1]*1000-58; zet('Veranda - waaier %d'%(i+1),_tr(spin(b-a),schuif((a+b)/2,yp,zb0)),G6,'roomwit')
b=-yp-123; M=vlak((px[0],0),(px[0],YV))[0]; zet('Veranda - waaier zijkant',_tr(spin(b),M*schuif(-yp/2+32,0,zb0)),G6,'roomwit')
MZ=vlak((XV-.02,0),(XV-.02,YV))[0]; bekleed(assen(MZ),sbox(0,-60,-YV*1000-110,600),RJ('vil'),G6); zet('Veranda - zijmuurtje',box(XV*1000-18,XV*1000+130,YV*1000+110,0,-200,600),G6,'voegv'); zet('Veranda - zijmuur afdekking',box(XV*1000-60,XV*1000+170,YV*1000+100,0,600,690),G6,'kunststeen')
bz=zb1; ba=Part.makeLoft([Part.makePolygon([V(e*a,f*c,z) for e,f in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]) for a,c,z in((62,45,0),(62,45,70),(48,36,95),(60,44,430),(60,44,520))],True,True); ba=comp([ba,box(-74,74,-52,52,515,560),box(-66,66,-48,48,560,600)])      # platte balusters met kapiteel
xs=np.linspace(XV*1000+230,XC*1000-90,26); ys=np.linspace(yp+230,-140,8); reeks('Balkon - balusters',ba,[schuif(x,yp-40,bz+70) for x in xs]+[schuif(XV*1000,y,bz+70)*kwart(1) for y in ys],G6,'roomwit')
zet('Balkon - leuning en onderregel',comp([box(XV*1000+95,XC*1000,yp-125,yp+45,bz+670,bz+780),box(XV*1000-85,XV*1000+85,yp+55,-5,bz+670,bz+780),box(XV*1000+95,XC*1000,yp-95,yp+15,bz,bz+70),box(XV*1000-55,XV*1000+55,yp+55,-5,bz,bz+70),box(XV*1000-95,XV*1000+95,yp-135,yp+55,bz,bz+800),box(XV*1000-115,XV*1000+115,yp-155,yp+75,bz+800,bz+845)]),G6,'roomwit'); log('veranda')
zet('Stoep tuindeuren',comp([box(3150,4900,-640,-330,-200,300),box(3150,4900,-950,-640,-200,150),box(3150,4900,-330,-12,-200,455)]),G1,'hardsteen')
# kuip met plant [F]: kuip in het model, blad alleen in de render
zet('Plantenkuip',comp([Part.makeCone(330,420,560,V(9300,-5600,0)),Part.makeCylinder(432,30,V(9300,-5600,120)),Part.makeCylinder(452,30,V(9300,-5600,430))]),G8,'eikdonker')
# ================================================================ 8. terrein: grindpad om het huis, gazon met perken [F] vorm vrij getekend [A]
def vl(nm,P,z0,z1,kl): zet(nm,comp([Part.Face([Part.makePolygon([V(x*1000,y*1000,z0*1000) for x,y in q.coords]) for q in[g.exterior]+list(g.interiors)]).extrude(V(0,0,(z1-z0)*1000)) for g in getattr(P,'geoms',[P]) if g.geom_type=='Polygon' and g.area>.05]),G8,kl)
ell=lambda x,y,a,b,t=0:shapely.affinity.rotate(shapely.affinity.scale(shapely.Point(x,y).buffer(1,48),a,b),t); huis=UU([sbox(0,0,XB,Y1),sbox(XW,Y1,XB,Y2),sbox(XB,YM,XS,YA_),sbox(XC,YT,XD,YS),sbox(XV,YV,XC,1)]).buffer(-.15); T_=ell(7.5,-3,24,21); gz=ell(11.5,-14.2,13.5,7.6,-4); g2=UU([ell(-9.5,-3.5,7.2,9.5,12),ell(22.5,9.,4.6,7.5,0),ell(6,17.,13,3.6,0)]).intersection(T_); pk=ell(.6,-3.3,2.7,1.35,4); p2=ell(17.6,-3.6,1.5,.9,20); kr_=UU([gz,g2,pk,p2]); vl('Grindpad',T_.difference(huis).difference(kr_).difference(UU([pk,p2]).buffer(.10)).buffer(-.004).buffer(.002).simplify(.004),-.5,-.02,'halfverharding'); vl('Gazon',UU([gz,g2]).difference(huis),-.5,.015,'gras'); vl('Perken',UU([pk,p2]),-.5,.09,'aarde'); vl('Perkranden',UU([pk,p2]).buffer(.10).difference(UU([pk,p2])),-.4,.10,'kunststeen')
# planten: vlasplant in de kuip [F], bloemperken [A]
rp_=np.random.default_rng(5); B_=[]
def vier(q): q=np.array(q); return np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]])
for i in range(80):                               # smalle opgaande bladen
    t=rp_.uniform(0,6.28); L=rp_.uniform(950,1700); hel=rp_.uniform(.10,.85); p0=np.array([9300+220*math.cos(t),-5600+220*math.sin(t),480]); d=np.array([math.cos(t),math.sin(t),0.]); w=np.array([-math.sin(t),math.cos(t),0])*32; pt=[p0+d*L*hel*s**1.5+np.array([0,0,L*s*(1-.30*hel*s)]) for s in(0,.35,.7,1.)]
    for k_,(a_,b_) in enumerate(zip(pt,pt[1:])): f1,f2=(1,.95,.6)[k_],(.95,.6,.05)[k_]; B_.append([a_-w*f1,a_+w*f1,b_+w*f2,b_-w*f2])
mesh('Vlasplant in de kuip',vier(B_),G8,'olijf')
def pluk(n,r,zc,m):                               # n blaadjes (vierhoeken) in een bol
    q=rp_.normal(size=(n,3)); q/=np.linalg.norm(q,axis=1)[:,None]; p=q*(r*rp_.uniform(.6,1.05,n))[:,None]*[1,1,.8]+[0,0,zc]; a_=rp_.normal(size=(n,3)); a_/=np.linalg.norm(a_,axis=1)[:,None]; c_=np.cross(a_,q+rp_.normal(size=(n,3))*.4); c_/=np.linalg.norm(c_,axis=1)[:,None]; s=(m*rp_.uniform(.7,1.3,n))[:,None]; return vier(np.stack([p-a_*s,p-c_*s*.6,p+a_*s,p+c_*s*.6],1))
pm=[]
for cx,cy,a_,b_,t0,n in((.6,-3.3,2.45,1.12,4,72),(17.6,-3.6,1.3,.72,20,26)):
    k_=0
    while k_<n:
        x_,y_=rp_.uniform(-1,1,2)
        if x_*x_+y_*y_>.95: continue
        t=math.radians(t0); X_,Y_=x_*a_,y_*b_; pm.append(schuif((cx+X_*math.cos(t)-Y_*math.sin(t))*1000,(cy+X_*math.sin(t)+Y_*math.cos(t))*1000,80)*kwart(k_%4)); k_+=1
mesh('Perkplanten - blad',pluk(130,185,150,46),G8,'blad2',pm)
bl_=[pluk(9,1,0,30)*1.+[rp_.uniform(-150,150),rp_.uniform(-150,150),rp_.uniform(250,330)] for _ in range(8)]; bl_=np.concatenate(bl_); mesh('Perkplanten - bloemen rood',bl_,G8,'bloem',pm[::2]); mesh('Perkplanten - bloemen wit',bl_,G8,'bloemw',pm[1::2])
for nm,(g,l) in MAS.items(): s=fuse(l); c=GAT.get(nm,[]); zet(nm+' - muren',s.cut(comp(c)) if c else s,g,'voegv')
BD=0
for (g,kl),l in sorted(BUF.items()): t=np.concatenate([x for x in l if len(x)] or [np.zeros((0,3,3))]); BD+=len(t); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
log('%d driehoeken bekleding'%BD); os.makedirs(ROOT+'/scripts/lokaal',exist_ok=True); json.dump({'gazon':[[list(q.exterior.coords)]+[list(i.coords) for i in q.interiors] for q in getattr(UU([gz,g2]).difference(huis),'geoms',[UU([gz,g2]).difference(huis)])]},open(ROOT+'/scripts/lokaal/gazon.json','w'))          # voor de grassprieten in de renders
_dub=[(round(p_.intersection(t_).area/1e6,2),tuple(round(k/1000,1) for k in a__[0])) for i_,(a__,p_) in enumerate(VLK) for b__,r__ in VLK[:i_] for t_ in[invlak(a__,b__,r__)] if t_ is not None and p_.intersection(t_).area>5e4]; log('DUBBEL: %d %s'%(len(_dub),_dub[:9]))
opslaan()
