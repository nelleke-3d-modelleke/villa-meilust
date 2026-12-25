"""Maten van villa Meilust uit twee foto's tegelijk (ansichtkaart ca. 1910 en kleurenfoto ca. 1989-1992). Elk punt is (x, y, z) met namen; gelijke namen delen een maat.
x = langs de voorgevel naar rechts, y = het huis in, z = omhoog, 0 = maaiveld. Schaal: afstand tussen de twee tegelbanden (zb1-zb0) = SCH."""
import numpy as np
from scipy.optimize import least_squares
SCH=4.2     # 68 baksteenlagen (geteld in de sloopfoto) van ca. 62 mm
A,B,C3,C4,C5=(60,180,3),(60,540,3),(40,0,4),(40,200,4),(390,90,4); u=lambda c,a,b:(c[0]+a/c[2],c[1]+b/c[2])
H=[('0','0','zs1',u(C4,752,545)),('0','0','zb1',u(C4,766,222)),('0','0','zb0',u(C4,745,853)),('0','0','zt',u(C3,768,395)),('xb','0','zb1',u(C4,1447,300)),('xb','0','zt',u(C3,1447,545)),('0','0','zs2',u(C3,757,788)),
('0','yL1','zs1',u(C4,425,622)),('0','yL1','zb1',u(C4,428,330)),('0','yL1','zs2',u(C3,432,915)),('0','yL1','zt',u(C3,430,550)),('-p','yL1','zs1',u(C4,290,610)),('-p','yL1','zb1',u(C4,290,318)),('-p','yL1','zs2',u(C3,295,900)),('-p','yL2','zs1',u(C4,35,670)),('-p','yL2','zb1',u(C4,35,402)),('-p','yL2','zs2',u(C3,38,1018)),
('x1l','0','zq0',u(C4,888,855)),('x1r','0','zq0',u(C4,1066,858)),('x2l','0','zq0',u(C4,1178,862)),('x2r','0','zq0',u(C4,1335,864)),('t1','0','zq1',u(C4,978,250)),('t2','0','zq1',u(C4,1240,285)),('t1','0','zts',u(C4,972,460)),('t2','0','zts',u(C4,1250,488)),
('k1','0','zk0',u(C3,1003,725)),('k2','0','zk0',u(C3,1245,770)),('k1','0','zt',u(C3,1003,465)),('k2','0','zt',u(C3,1245,515)),
('m1l','yM','zq1m',u(C5,120,760)),('m1r','yM','zq1m',u(C5,250,778)),('m2l','yM','zq1m',u(C5,352,795)),('m2r','yM','zq1m',u(C5,475,808)),('xb','yMx','zb1',None),('xc','yM','zb1',u(C5,560,825)),('xc','yM','zcm',u(C5,565,640)),
('xc','yR','zb1',u(C5,770,790)),('xc','yR','zs2r',u(C5,769,592)),('xc','yR','zs1r',u(C5,775,1055)),('xc','yR','zb0',u(C5,783,1305)),('xc','yR','zpr',u(C5,785,1575)),('xc','yR','zgo',u(C5,765,365)),
('xd','yR','zb1',u(C5,1075,830)),('xd','yR','zs2r',u(C5,1078,650)),('xd','yR','zs1r',u(C5,1090,1085)),('xd','yR','zb0',u(C5,1095,1312)),('xd','yR','zpr',u(C5,1112,1570)),('xd','yR','z0',u(C5,1115,1640)),
('r1','yR','zq0r',u(C5,882,1305)),('r2','yR','zq0r',u(C5,990,1308)),('l1','yR','zlo',u(C5,822,1045)),('l2','yR','zlo',u(C5,1040,1062)),('w1','yR','zw1',u(C5,880,360)),('w1','yR','zw0',u(C5,880,545)),('w2','yR','zw0',u(C5,955,560)),
('xv','yV','zvt',u(C5,190,1000)),('xv','yV','zvb',u(C5,190,1050)),('xv','yV','z0',u(C5,190,1668)),('xv','0','zvt',u(C5,20,1040)),('xv','0','zvb',u(C5,22,1078)),('xc','yV','zvb',u(C5,778,1092)),('p2','yV','zvb',u(C5,400,1066)),('p3','yV','zvb',u(C5,592,1080)),
('kl','yo','zki',u(C3,1040,75)),('kr','yo','zki',u(C3,1255,140)),('kl','yo','zko',u(C3,1030,28)),('kr','yo','zko',u(C3,1275,110)),('el','yo','ze',u(C3,738,245)),('er','yo','ze',u(C3,1515,455)),('xh','yh','znr',u(C3,1080,0)),
('xb','yMe','zme',u(C5,55,480)),('xc','yMe','zme',u(C5,590,575)),('xb','yMt','zmt',u(C5,50,300)),('cx','cy','zc',u(C5,243,170)),('-p','yLm','zln',u(C3,143,165))]
W=[('0','0','zb0',u(B,62,655)),('0','0','zp',u(B,62,945)),('xb','0','zt',u(A,735,745)),('xb','0','zb1',u(B,728,175)),('x1l','0','zq0',u(B,205,668)),('x1r','0','zq0',u(B,365,672)),('x2l','0','zq0',u(B,475,676)),('x2r','0','zq0',u(B,618,680)),('x2l','0','zd',u(B,475,952)),
('t2','0','zts',u(B,533,335)),('t2','0','zq1',u(B,528,152)),('m1l','yM','zq1m',u(B,808,205)),('m1r','yM','zq1m',u(B,938,218)),('m2l','yM','zq1m',u(B,1035,232)),('m2r','yM','zq1m',u(B,1153,245)),('xc','yM','zb1',u(B,1245,248)),
('xc','yR','zs1r',u(B,1405,455)),('xc','yR','zb1',u(B,1405,212)),('xc','yR','zs2r',u(B,1405,30)),('xc','yR','zb0',u(B,1405,685)),('xc','yR','zpr',u(B,1410,925)),('xd','yR','zs2r',u(B,1722,80)),('xc','yR','zg',u(A,1400,795)),('xr','yR','zar',u(A,1562,580)),
('l1','yR','zlo',u(B,1455,452)),('l2','yR','zlo',u(B,1680,468)),('r1','yR','zq0r',u(B,1505,695)),('r2','yR','zq0r',u(B,1610,700)),('w1','yR','zw1',u(A,1525,870)),('w1','yR','zw0',u(A,1525,1065)),('w2','yR','zw0',u(A,1614,1082)),
('xv','yV','zvt',u(B,822,406)),('xv','yV','zvb',u(B,822,440)),('xv','yV','z0',u(B,828,1012)),('xv','0','zvt',u(B,700,432)),('xv','0','zvb',u(B,702,460)),('xc','yV','zvt',u(B,1400,440)),('p2','yV','zvb',u(B,1035,455)),('p3','yV','zvb',u(B,1220,470)),
('kr','yo','zki',u(A,543,365)),('kr','yo','zko',u(A,555,335)),('er','yo','ze',u(A,795,665)),('xh','yh','znr',u(A,385,232)),('xb','yMe','zme',u(A,735,1015)),('xc','yMe','zme',u(A,1255,1110)),('xb','yMt','zmt',u(A,735,850)),('cx','cy','zc',u(A,995,760))]
H=[p for p in H if p[3]]; F=[(H,(1000,653)),(W,(653,1000))]
N=sorted({n for f,_ in F for p in f for n in p[:3]}-{'0','z0','-p','zb1','xr','xh','kl','kr','el','er','yLm'})+['p','k','o']; I={n:i for i,n in enumerate(N)}
G=dict(xb=6.5,xc=12.5,xd=17,yL1=5,yL2=11,p=1,yM=1.5,yR=-1.5,yV=-1.8,xv=6.5,x1l=1.5,x1r=3,x2l=4,x2r=5.3,t1=2,t2=4.7,k1=2,k2=4.7,m1l=7.5,m1r=8.8,m2l=10,m2r=11.2,r1=14,r2=15.4,l1=13.3,l2=16.2,w1=14.2,w2=15.2,p2=8.5,p3=10.5,zs1=4.8,zb0=2.9,zt=11.5,zs2=9,zq0=2.9,zq1=7.5,zts=5.5,zk0=9.8,zq1m=7.5,zcm=8.5,zs2r=8.8,zs1r=4.8,zp=.9,zg=10.5,zq0r=2.9,zlo=5,zw1=10.5,zw0=9.2,zvt=5,zvb=4.7,zar=13.5,zgo=10.5,zpr=.6,zd=.6,k=1.2,o=.5,yo=-.5,zki=14,zko=14.3,ze=11.3,yh=1.5,znr=15.5,yMe=-.2,zme=9,yMt=2,zmt=10.5,cx=11,cy=3,zc=12.5,zln=14)
def val(n,v): return 0. if n in('0','z0') else -v[I['p']] if n=='-p' else v[I['zb0']]+SCH if n=='zb1' else (v[I['xc']]+v[I['xd']])/2 if n=='xr' else v[I['xb']]/2 if n=='xh' else v[I['xb']]/2-v[I['k']] if n=='kl' else v[I['xb']]/2+v[I['k']] if n=='kr' else -v[I['o']] if n=='el' else v[I['xb']]+v[I['o']] if n=='er' else (v[I['yL1']]+v[I['yL2']])/2 if n=='yLm' else v[I[n]]
def rot(a,b,c):
    ca,sa,cb,sb,cc,sc=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c); f=np.array([sa*cb,ca*cb,sb]); r=np.array([ca,-sa,0.]); o=np.cross(r,f); return np.stack([cc*r+sc*o,sc*r-cc*o,f])
def proj(q,X,wh): R=rot(*q[3:6]); c=(X-q[:3])@R.T; return np.stack([c[:,0]/c[:,2]*q[6]*1000+wh[0]/2,c[:,1]/c[:,2]*q[6]*1000+wh[1]/2+q[7]*1000],1)
P0=[[-15,-28,1.2,np.radians(41),.1,0,1.0,0],[-14.5,-34,1.5,np.radians(32),.2,0,1.5,0]]
def res(z,alles=0):
    v=z[16:]; r=[]
    for k,(f,wh) in enumerate(F): X=np.array([[val(n,v) for n in p[:3]] for p in f]); r.append(proj(z[8*k:8*k+8],X,wh)-np.array([p[3] for p in f]))
    if alles: return r
    pr=np.array([(z[6]-1.1)*2,(z[14]-1.3)*2,(z[2]-1.65)*20,(z[10]-1.6)*20,z[7]*8,z[15]*4,*[(v[I[a]]-G[a])*.1 for a in N]]); return np.r_[np.concatenate(r).ravel(),pr]
if __name__=='__main__':
    s=least_squares(res,np.r_[P0[0],P0[1],[G[n] for n in N]],loss='soft_l1',f_scale=1.5,max_nfev=600,x_scale='jac'); v=s.x[16:]; R=res(s.x,1)
    for k in(0,1): print('camera',np.round(s.x[8*k:8*k+8],3),'rms %.2f px'%np.sqrt((R[k]**2).sum(1).mean()))
    print({n:round(float(v[I[n]]),2) for n in N})
    for r,(f,_) in zip(R,F): d=np.hypot(*r.T); print([(f[i][:3],round(d[i],1)) for i in np.argsort(-d)[:7]])
    np.save(__file__.replace('.py','.npy'),s.x)

def oog(k,px,vlak,w):                             # pixel -> punt in het vlak 'x', 'y' of 'z' = w
    z=np.load(__file__.replace('.py','.npy')); q=z[8*k:8*k+8]; wh=F[k][1]; d=np.array([(px[0]-wh[0]/2)/q[6]/1000,(px[1]-wh[1]/2-q[7]*1000)/q[6]/1000,1])@rot(*q[3:6]); i='xyz'.index(vlak); return q[:3]+d*(w-q[i])/d[i]
def maat(): z=np.load(__file__.replace('.py','.npy')); v=z[16:]; return {n:float(val(n,v)) for n in set(N)|{'zb1','xr','xh','kl','kr','el','er','yLm'}}
