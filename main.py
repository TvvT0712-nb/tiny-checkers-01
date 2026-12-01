import json as j,os,sys,urllib.request as w
def S(r,f):
 return None if r<0 or r>7 or f<0 or f>7 or f%2!=r%2 else r*4+(f-r%2)//2
N=[];P=[];M=[];K=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4)%2;n=[];p=[];c=4-abs(f-3.5)
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  d=S(r+a,f+b)
  if d is not None:n.append((d,a,b))
  l=S(r+2*a,f+2*b)
  if d is not None and l is not None:p.append((d,l,a,b))
 N.append(tuple(n));P.append(tuple(p))
 M.append(100+int(c)+10*(r==0)+6*(r==6));K.append(175+int(c*2))
V=[[-K[31-i]for i in range(32)],[-M[31-i]for i in range(32)],[0]*32,M,K]
Z=100000;T={};C=[0];B=[12000];Y={};H={}
class A(Exception):pass
def c(b,s,q,t,v,o):
 p=b[q];y=0
 for m,l,a,d in P[q]:
  if(p==1 and a<0)or(p==-1 and a>0)or b[m]*s>=0 or b[l]:continue
  y=1;x=b[m];b[q]=0;b[m]=0;z=(p==1 and l//4==7)or(p==-1 and l//4==0);b[l]=2*s if z else p;t.append(l);v.append(m)
  if z:o.append((tuple(t),tuple(v)))
  else:c(b,s,l,t,v,o)
  t.pop();v.pop();b[l]=0;b[m]=x;b[q]=p
 if not y and v:o.append((tuple(t),tuple(v)))
def g(b,s,z=0):
 o=[];t=[]
 for q,p in enumerate(b):
  if p*s<=0:continue
  k=len(o);c(b,s,q,[q],[],o)
  if len(o)==k:
   for d,a,_ in N[q]:
    if(p==1 and a<0)or(p==-1 and a>0)or b[d]:continue
    t.append(((q,d),()))
 return o if o or z else t
def f(b,e,m):
 t,v=m;o=b[t[0]];x=tuple(b[c]for c in v);e-=V[o+2][t[0]]
 for k,y in zip(v,x):e-=V[y+2][k];b[k]=0
 b[t[0]]=0;l=t[-1];p=o*2 if(o==1 and l//4==7)or(o==-1 and l//4==0)else o;b[l]=p;e+=V[p+2][l]
 return e,(o,p,x)
def U(b,e,m,u):
 o,p,x=u;t,v=m;l=t[-1];e-=V[p+2][l];b[l]=0
 for k,y in zip(v,x):b[k]=y;e+=V[y+2][k]
 b[t[0]]=o;e+=V[o+2][t[0]];return e
def o(x,b,t=None,y=0):
 k=Y.get(y,())
 return sorted(x,key=lambda m:(m!=t,-(sum(100 if abs(b[c])==1 else 175 for c in m[1])+(50 if(b[m[0][0]]==1 and m[0][-1]//4==7)or(b[m[0][0]]==-1 and m[0][-1]//4==0)else 0)+(900 if m in k else 0)+H.get((m[0][0],m[0][-1]),0))))
def q(b,s,e,al,be,y):
 C[0]+=1
 if C[0]>B[0]:raise A()
 v=e*s
 if v>=be:return be
 if v>al:al=v
 d=g(b,s,1)
 if not d:return al if g(b,s)else-Z+y
 for m in o(d,b,None,y):
  e2,u=f(b,e,m);x=-q(b,-s,e2,-be,-al,y+1);e=U(b,e2,m,u)
  if x>al:al=x
  if al>=be:break
 return al
def r(b,s,e,d,al,be,y):
 C[0]+=1
 if C[0]>B[0]:raise A()
 k=(tuple(b),s);n=T.get(k)
 if n and n[0]>=d:
  if n[2]==0:return n[1]
  if n[2]==1 and n[1]>=be:return n[1]
  if n[2]==2 and n[1]<=al:return n[1]
 if d<=0:return q(b,s,e,al,be,y)
 m=g(b,s)
 if not m:return -Z+y
 m=o(m,b,n[3] if n else None,y);v=-Z;w=m[0];a0=al
 for x in m:
  e2,u=f(b,e,x);z=-r(b,-s,e2,d-1,-be,-al,y+1);e=U(b,e2,x,u)
  if z>v:v,w=z,x
  if z>al:al=z
  if al>=be:
   k2=(x[0][0],x[0][-1]);H[k2]=H.get(k2,0)+d*d;Y[y]=(x,)+Y.get(y,())[:1];break
 F=2 if v<=a0 else(1 if v>=be else 0)
 if len(T)<200000:T[k]=(d,v,F,w)
 return v
def best(b,s):
 b=list(b)
 m=g(b,s)
 if not m:return None
 if len(m)==1:return m[0]
 m=o(m,b);w=m[0];e=sum(V[p+2][i]for i,p in enumerate(b)if p);n=sum(1 for p in b if p);B[0]=8000 if n>=20 else(12000 if n>=12 else 18000)
 for d in range(1,11):
  C[0]=0
  try:
   z=None;v=-Z;al=-Z
   for x in m:
    e2,u=f(b,e,x);t=-r(b,-s,e2,d-1,-Z,-al,1);e=U(b,e2,x,u)
    if t>v:v,z=t,x
    if t>al:al=t
   if z is not None:w=z;m.remove(w);m.insert(0,w)
  except A:break
 return w
def n(i):
 r,f=i//4,(i%4)*2+(i//4)%2
 return "abcdefgh"[f]+str(r+1)
def main():
 U2=os.environ.get("MAKEFUN_ENV_URL")
 if not U2:sys.exit("MAKEFUN_ENV_URL is not set")
 while 1:
  G=post(U2,"/game",{})
  if G.get("status")=="done":break
  while G.get("status")=="your_move":
   p=G["position"].split();b=[0]*32;D={'b':1,'B':2,'w':-1,'W':-2,'.':0}
   for i,ch in enumerate(p[0]):b[i]=D[ch]
   s=1 if p[1]=='b' else-1;v=best(b,s);ms="".join(n(x) for x in v[0]) if v else G["legal_moves"][0]
   if ms not in G["legal_moves"]:ms=G["legal_moves"][0]
   try:G=post(U2,"/move",{"game":G["game"],"move":ms})
   except Exception:G=post(U2,"/game",{})
def post(U2,path,body):
 q=w.Request(U2+path,data=j.dumps(body).encode(),headers={"content-type":"application/json"})
 with w.urlopen(q) as R:return j.load(R)
if __name__=="__main__":main()
