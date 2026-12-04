# Tiny checkers engine: iterative-deepening alpha-beta (depth 6-8 by piece
# count, fixed 20000-node budget per depth) with capture quiescence, a
# transposition table and piece-square evaluation. Deterministic: no clock.
import os,json,urllib.request as u
from array import array
U=os.environ['MAKEFUN_ENV_URL']
NM=[]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);NM.append(chr(97+f)+str(r+1))
D=[(1,-1),(1,1),(-1,-1),(-1,1)]
ST=[[-1]*4 for _ in range(32)];JM=[[0]*4 for _ in range(32)]
for s in range(32):
 r=s//4;f=2*(s%4)+(r&1)
 for d,(dr,df) in enumerate(D):
  r2=r+dr;f2=f+df
  if 0<=r2<8 and 0<=f2<8 and (r2+f2)%2==0:
   ST[s][d]=r2*4+(f2-(r2&1))//2;r3=r+2*dr;f3=f+2*df
   if 0<=r3<8 and 0<=f3<8:JM[s][d]=(r2*4+(f2-(r2&1))//2,r3*4+(f3-(r3&1))//2)
PM=[0]*32;PK=[0]*32
for s in range(32):
 r=s//4;f=2*(s%4)+(r&1);PM[s]=100+6*r+(8 if r==0 else 0)+(3 if 2<=r<=5 and 2<=f<=5 else 0);PK[s]=168+(4 if 2<=r<=5 else 0)+(2 if 2<=f<=5 else 0)
def E(b,s):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=PM[i]
  elif p==2:v+=PK[i]
  elif p==-1:v-=PM[31-i]
  elif p==-2:v-=PK[31-i]
 return s*v+4
def C(b,s,w,P,O):
 p=b[s];a=0
 for d in (range(4) if p*p==4 else ((0,1) if w>0 else (2,3))):
  j=JM[s][d]
  if j:
   m,l=j
   if not b[l] and b[m]*w<0:
    a=1;q=b[m];b[m]=0;b[s]=0;r=l//4
    if p*p==1 and ((w>0 and r==7) or (w<0 and r==0)):b[l]=w*2;O.append(P+[l]);b[l]=0
    else:b[l]=p;C(b,l,w,P+[l],O);b[l]=0
    b[s]=p;b[m]=q
 if not a and len(P)>1:O.append(P)
def G(b,w):
 O=[]
 for s in range(32):
  p=b[s]
  if p*w>0:
   for d in (range(4) if p*p==4 else ((0,1) if w>0 else (2,3))):
    j=JM[s][d]
    if j:
     m,l=j
     if not b[l] and b[m]*w<0:C(b,s,w,[s],O);break
 if O:return O
 for s in range(32):
  p=b[s]
  if p*w>0:
   for d in (range(4) if p*p==4 else ((0,1) if w>0 else (2,3))):
    t=ST[s][d]
    if t>=0 and not b[t]:O.append([s,t])
 return O
def A(b,m,w):
 p=b[m[0]];b[m[0]]=0
 for a,c in zip(m,m[1:]):
  z=c//4-a//4
  if z*z==4:
   r1=a//4;f1=2*(a%4)+(r1&1);r2=c//4;f2=2*(c%4)+(r2&1);rm=(r1+r2)//2;fm=(f1+f2)//2;b[rm*4+(fm-(rm&1))//2]=0
 e=m[-1];r=e//4;b[e]=w*2 if p*p==1 and ((w>0 and r==7) or (w<0 and r==0)) else p
class X(Exception):pass
N=[0];CAP=20000;TT={};MA=100000
def Q(b,w,al,be,pl):
 N[0]+=1
 if N[0]>CAP:raise X
 mv=G(b,w)
 if not mv:return -MA+pl
 v=E(b,w)
 if v>=be:return be
 if v>al:al=v
 for m in mv:
  if len(m)>1:
   n=array('b',b);A(n,m,w);v=-Q(n,-w,-be,-al,pl+1)
   if v>=be:return be
   if v>al:al=v
 return al
def R(b,w,d,al,be,pl):
 N[0]+=1
 if N[0]>CAP:raise X
 if len(TT)>200000:TT.clear()
 k=(bytes(b),w);e=TT.get(k);tm=0
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>al:al=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if al>=be:return e[1]
  tm=e[3]
 if d<=0:return Q(b,w,al,be,pl)
 mv=G(b,w)
 if not mv:return -MA+pl
 mv.sort(key=lambda m:(m!=tm,-len(m)))
 bs=0;a0=al
 for m in mv:
  n=array('b',b);A(n,m,w);v=-R(n,-w,d-1,-be,-al,pl+1)
  if v>=be:TT[k]=(d,be,1,m);return be
  if v>al:al=v;bs=m
 TT[k]=(d,al,0 if al>a0 else 2,bs)
 return al
def B(b,w):
 n=sum(1 for p in b if p);Dm=8 if n<=12 else 7 if n<=18 else 6;ms=G(b,w)
 if not ms:return []
 bm=ms[0]
 for d in range(1,Dm+1):
  N[0]=0
  try:
   ms.sort(key=lambda m:(m!=bm,-len(m)));al=-10**9
   for m in ms:
    n=array('b',b);A(n,m,w);v=-R(n,-w,d-1,-10**9,-al,1)
    if v>al:al=v;bm=m
  except X:break
 return bm
def P(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'});return json.load(u.urlopen(q))
CM={'.':0,'b':1,'B':2,'w':-1,'W':-2}
st=P('/game',{})
while 1:
 if st.get('status')=='done':break
 if st.get('status')=='over':st=P('/game',{});continue
 L=st.get('legal_moves') or []
 if not L:st=P('/resign',{'game':st['game']});continue
 if len(L)==1:mv=L[0]
 else:
  ps,sd,_=st['position'].split(' ');b=array('b',(CM[c] for c in ps));mv=''.join(NM[s] for s in B(b,1 if sd=='b' else -1))
  if mv not in L:mv=L[0]
 st=P('/move',{'game':st['game'],'move':mv})
