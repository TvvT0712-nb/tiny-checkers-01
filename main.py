import json as J,os,time,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
Q=[(i//4,(i%4)*2+(i//4)%2) for i in range(32)]
A=[[] for _ in range(32)];P=[[] for _ in range(32)]
for i,(r,f) in enumerate(Q):
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   j=a*4+(b-a%2)//2;A[i].append((j,dr));c,d=r+2*dr,f+2*df
   if 0<=c<8 and 0<=d<8:P[i].append((j,c*4+(d-c%2)//2,dr))
I=100000;TT={};K=[None]*128;H={};N=[0];DL=[0];BM=[None]
TM=time.monotonic
class X(Exception):pass
def df(B,i,p,s,pa,o):
 j=0
 for v,l,dr in P[i]:
  if p*p==1 and dr!=s:continue
  q=B[v]
  if q and q*s<0 and not B[l]:
   j=1
   if p*p==1 and Q[l][0]==(7 if s>0 else 0):o.append(pa+[l])
   else:B[v]=0;B[i]=0;B[l]=p;df(B,l,p,s,pa+[l],o);B[v]=q;B[i]=p;B[l]=0
 if not j and len(pa)>1:o.append(pa)
def cp(B,s):
 o=[]
 for i,p in enumerate(B):
  if p*s>0:df(B,i,p,s,[i],o)
 return o
def qu(B,s):return [[i,j] for i,p in enumerate(B) if p*s>0 for j,dr in A[i] if not B[j] and (p*p!=1 or dr==s)]
def ap(B,v):
 C=B[:];p=C[v[0]];C[v[0]]=0
 for a,b in zip(v,v[1:]):
  if abs(Q[b][0]-Q[a][0])==2:
   r=(Q[a][0]+Q[b][0])//2;f=(Q[a][1]+Q[b][1])//2;C[r*4+(f-r%2)//2]=0
 if p*p==1 and Q[v[-1]][0]==(7 if p>0 else 0):p*=2
 C[v[-1]]=p;return C
def ev(B,s):
 m=e=n=0
 for i,p in enumerate(B):
  if p:
   n+=1;r,f=Q[i];a=abs(p);g=1 if p>0 else -1;m+=(100 if a==1 else 140)*g
   e+=((5*(r if p>0 else 7-r)+(2 if f in(3,4) else 0)) if a==1 else 3-abs(2*f-7)//2)*g
 e+=m+m*(24-n)//48;return e if s>0 else -e
def ck():
 N[0]+=1
 if N[0]&1023==0 and (N[0]>60000 or TM()>DL[0]):raise X
def qs(B,s,a,b,y):
 ck();st=ev(B,s)
 if st>=b:return b
 if st>a:a=st
 c=cp(B,s)
 if not c:return -I+y if not qu(B,s) else a
 c.sort(key=lambda v:-len(v))
 for v in c:
  sc=-qs(ap(B,v),-s,-b,-a,y+1)
  if sc>=b:return b
  if sc>a:a=sc
 return a
def sr(B,s,d,a,b,y):
 ck();ky=(tuple(B),s);en=TT.get(ky);tm=None
 if en and en[0]>=d:
  sc,fl,v=en[1],en[2],en[3];tm=v
  if y==0 and tm:BM[0]=tm
  if fl==0:return sc
  if fl==1 and sc>=b:return sc
  if fl==2 and sc<=a:return sc
 c=cp(B,s);ms=c if c else qu(B,s)
 if len(ms)==1:d+=1
 if d<=0:return qs(B,s,a,b,y)
 if d>=3 and b==a+1 and not c and abs(b)<90000:
  nb=b+10*d;vd=d*2//5;sc=sr(B,s,vd,nb-1,nb,y+1)
  if sc>=nb:return sc-10*d
 ms.sort(key=lambda v:(0 if v!=tm else -1000000)-(1000 if len(v)>2 or abs(Q[v[1]][0]-Q[v[0]][0])>1 else 0)-(500 if y<128 and K[y]==v else 0)-H.get((s,v[0],v[1]),0))
 be=-I;bm=None;al=a
 for ix,v in enumerate(ms):
  C=ap(B,v);ca=len(v)>2 or abs(Q[v[1]][0]-Q[v[0]][0])>1
  if ix>=3 and d>=3 and not ca:
   sc=-sr(C,-s,d-2,-b,-al,y+1)
   if sc>al:sc=-sr(C,-s,d-1,-b,-al,y+1)
  else:sc=-sr(C,-s,d-1,-b,-al,y+1)
  if sc>be:be=sc;bm=v
  if sc>al:al=sc
  if al>=b:
   if not ca and y<128:K[y]=v;H[(s,v[0],v[1])]=H.get((s,v[0],v[1]),0)+d*d
   break
 fl=1 if be>=b else (2 if be<=a else 0)
 if len(TT)>200000:TT.clear()
 TT[ky]=(d,fl,be,bm)
 if y==0:BM[0]=bm
 return be
def ro(B,s):
 c=cp(B,s);ms=c if c else qu(B,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 DL[0]=TM()+9.0;be=ms[0];pr=0
 for d in range(1,13):
  N[0]=0;a=pr-40;b=pr+40
  try:
   sc=sr(B,s,d,a,b,0)
   if sc<=a or sc>=b:sc=sr(B,s,d,-I,I,0)
   if BM[0]:be=BM[0]
   pr=sc
  except X:break
 return be
def po(p,bo):
 q=U.Request(E+p,data=J.dumps(bo).encode(),headers={"content-type":"application/json"})
 with U.urlopen(q) as r:return J.load(r)
def ch(g):
 t=g["position"].split();B=[0]*32
 for i,c in enumerate(t[0]):B[i]=[0,1,2,-1,-2]['.bBwW'.find(c)]
 s=1 if t[1]=='b' else -1
 try:v=ro(B,s)
 except Exception:v=None
 if v is None:return g["legal_moves"][0]
 x="".join(chr(97+Q[z][1])+str(Q[z][0]+1) for z in v)
 return x if x in g["legal_moves"] else g["legal_moves"][0]
while True:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  v=ch(g)
  try:g=po("/move",{"game":g["game"],"move":v})
  except Exception:g=po("/game",{})
