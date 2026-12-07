import json as J,os,time,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"];F="abcdefgh";Q=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;Q.append((r,f))
A=[[] for _ in range(32)];P=[[] for _ in range(32)]
for i,(r,f) in enumerate(Q):
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   j=a*4+(b-a%2)//2;A[i].append((j,dr));c,d=r+2*dr,f+2*df
   if 0<=c<8 and 0<=d<8:P[i].append((j,c*4+(d-c%2)//2,dr))
I=100000;D={};K=[None]*128;H={};N=[0];G=20000;W=[0];R=[None]
V=[-140,-100,0,100,140];Y=[]
for r,f in Q:
 k=(3-abs(2*f-7)//2)*2;Y.append([-k,-(7-r)*4,0,r*4,k])
TM=time.monotonic
class X(Exception):pass
def df(B,i,p,s,pa,o):
 aj=0;mn=p==1 or p==-1
 for v,l,dr in P[i]:
  if mn and dr!=s:continue
  q=B[v]
  if q and q*s<0 and not B[l]:
   aj=1
   if mn and Q[l][0]==(7 if s>0 else 0):o.append(pa+[l])
   else:B[v]=0;B[i]=0;B[l]=p;df(B,l,p,s,pa+[l],o);B[v]=q;B[i]=p;B[l]=0
 if not aj and len(pa)>1:o.append(pa)
def cp(B,s):
 o=[]
 for i,p in enumerate(B):
  if p*s>0:df(B,i,p,s,[i],o)
 return o
def qu(B,s):
 return [(i,j) for i,p in enumerate(B) if p*s>0 for j,dr in A[i] if not B[j] and (p==2 or p==-2 or dr==s)]
def md(a,b):
 x,y=Q[a],Q[b];r=(x[0]+y[0])//2;f=(x[1]+y[1])//2
 return r*4+(f-r%2)//2
def ap(B,v):
 C=B[:];p=C[v[0]];C[v[0]]=0
 for a,b in zip(v,v[1:]):
  if abs(Q[b][0]-Q[a][0])==2:C[md(a,b)]=0
 if (p==1 or p==-1) and (Q[v[-1]][0]==7 if p>0 else Q[v[-1]][0]==0):p*=2
 C[v[-1]]=p
 return C
def ev(B,s):
 m=n=e=0
 for i,p in enumerate(B):
  if p:n+=1;m+=V[p+2];e+=Y[i][p+2]
 e+=m+m*(24-n)//48
 return e if s>0 else -e
def od(B,ms,s,y,tm):
 def k(v):
  if tm and v==tm:return -1000000
  c=len(v)>2 or abs(Q[v[1]][0]-Q[v[0]][0])==2
  z=(-1000 if c else 0)-100*max(0,len(v)-2)
  if y<128 and K[y]==v:z-=500
  return z-H.get((s,v[0],v[1]),0)
 ms.sort(key=k)
def qs(B,s,a,b,y):
 N[0]+=1
 if (N[0]&1023)==0 and (N[0]>G or TM()>W[0]):raise X
 st=ev(B,s)
 if st>=b:return b
 if st>a:a=st
 c=cp(B,s)
 if not c:
  if not qu(B,s):return -I+y
  return a
 c.sort(key=lambda v:-len(v))
 for v in c:
  sc=-qs(ap(B,v),-s,-b,-a,y+1)
  if sc>=b:return b
  if sc>a:a=sc
 return a
def sr(B,s,d,a,b,y):
 N[0]+=1
 if (N[0]&1023)==0 and (N[0]>G or TM()>W[0]):raise X
 ky=(tuple(B),s);en=D.get(ky);tm=None
 if en and en[0]>=d:
  sc,fl,v=en[1],en[2],en[3];tm=v
  if y==0 and tm:R[0]=tm
  if fl==0:return sc
  if fl==1 and sc>=b:return sc
  if fl==2 and sc<=a:return sc
 c=cp(B,s)
 ms=c if c else qu(B,s)
 if len(ms)==1:d+=1
 if d<=0:return qs(B,s,a,b,y)
 if d>=3 and b==a+1 and not c and abs(b)<90000:
  nb=b+10*d;vd=d*2//5
  sc=sr(B,s,vd,nb-1,nb,y+1)
  if sc>=nb:return sc-10*d
 od(B,ms,s,y,tm)
 be=-I;bm=None;al=a
 for ix,v in enumerate(ms):
  C=ap(B,v)
  ca=len(v)>2 or abs(Q[v[1]][0]-Q[v[0]][0])==2
  if ix>=3 and d>=3 and not ca:
   sc=-sr(C,-s,d-2,-b,-al,y+1)
   if sc>al:sc=-sr(C,-s,d-1,-b,-al,y+1)
  else:sc=-sr(C,-s,d-1,-b,-al,y+1)
  if sc>be:be=sc;bm=v
  if sc>al:al=sc
  if al>=b:
   if not ca and y<128:
    K[y]=v
    H[(s,v[0],v[1])]=H.get((s,v[0],v[1]),0)+d*d
   break
 fl=1 if be>=b else (2 if be<=a else 0)
 if len(D)>200000:D.clear()
 D[ky]=(d,fl,be,bm)
 if y==0:R[0]=bm
 return be
def ro(B,s):
 c=cp(B,s);ms=c if c else qu(B,s)
 if not ms:return None
 if len(ms)==1:return ms[0]
 W[0]=TM()+9.0
 be=ms[0];pr=0
 for d in range(1,13):
  N[0]=0
  a=pr-60;b=pr+60
  try:
   sc=sr(B,s,d,a,b,0)
   if sc<=a or sc>=b:sc=sr(B,s,d,-I,I,0)
   if R[0]:be=R[0]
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
 x="".join(F[Q[s][1]]+str(Q[s][0]+1) for s in v)
 return x if x in g["legal_moves"] else g["legal_moves"][0]
while True:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  v=ch(g)
  try:g=po("/move",{"game":g["game"],"move":v})
  except Exception:g=po("/game",{})
