import json,os
from urllib.request import urlopen
EU=os.getenv("MAKEFUN_ENV_URL")or exit(1)
Q=[(i//4,(i%4)*2+i//4%2)for i in range(32)]
E4=((-1,-1),(-1,1),(1,-1),(1,1))
S=[tuple((r+d)*4+((f+e)-(r+d)%2)//2 if 0<=r+d<8 and 0<=f+e<8 else -1 for d,e in E4)for r,f in Q]
D=[(0,1,2,3),(0,1),0,(2,3),(0,1,2,3)]
Ad=(0,0,2,4,7,11,16,0)
Mn=tuple(Ad[r]+(3 if 1<r<6 and 1<f<6 else 0)-(f%7==0)+(8-(f==4)*4 if f and r==0 else 0)for r,f in Q)
Kg=tuple(3*(min(f,7-f)+min(r,7-r))-6 for r,f in Q)
W=130
T=[tuple(-x for x in Kg[::-1]),tuple(-x for x in Mn[::-1]),(0,)*32,Mn,Kg]
G=[-W,-100,0,100,W]
z=1
Z=[[(z:=z*6364136223846793005&(1<<64)-1)for i in range(32)]for k in range(5)]
I=z
mt=ps=pc=zh=nn=bd=0
tt={};ki={};hi=[0]*2048
E=10**5
class X(Exception):pass
def C(b,s,i,p,h,c,o):
 a=0
 for d in D[p+2]:
  m=S[i][d];l=S[m][d] if m>=0 else-1
  if l>=0 and b[l]==0 and b[m]*s<0:
   a=1;q=b[m];b[m]=b[i]=0;w=abs(p)==1 and(l>27 if s==1 else l<4);v=2*s if w else p;b[l]=v
   if w:o.append((h+(l,),c+(m,)))
   else:C(b,s,l,v,h+(l,),c+(m,),o)
   b[l]=0;b[m]=q;b[i]=p
 if not a and len(h)>1:o.append((h,c))
def F(b,s):
 o=[]
 for i,p in enumerate(b):
  if p*s>0:C(b,s,i,p,(i,),(),o)
 return o
def M(b,s):
 o=F(b,s)
 if o:return o,1
 for i,p in enumerate(b):
  if p*s>0:
   for d in D[p+2]:
    t=S[i][d]
    if t>=0 and b[t]==0:o.append(((i,t),()))
 return o,0
def A(b,v,s):
 global mt,ps,pc,zh
 h,c=v;p=b[h[0]];zh^=Z[p+2][h[0]];ps-=T[p+2][h[0]];q=[]
 for x in c:
  w=b[x];q.append(w);zh^=Z[w+2][x];ps-=T[w+2][x];mt-=G[w+2];pc-=1;b[x]=0
 b[h[0]]=0;n=p
 if abs(p)==1 and(h[-1]>27 if s==1 else h[-1]<4):n=2*s;mt+=G[n+2]-G[p+2]
 b[h[-1]]=n;zh^=Z[n+2][h[-1]];ps+=T[n+2][h[-1]]
 return p,q,n
def U(b,v,s,u):
 global mt,ps,pc,zh
 h,c=v;p,q,n=u;zh^=Z[n+2][h[-1]];ps-=T[n+2][h[-1]]
 if n!=p:mt-=G[n+2]-G[p+2]
 b[h[-1]]=0
 for x,w in zip(c,q):
  b[x]=w;zh^=Z[w+2][x];ps+=T[w+2][x];mt+=G[w+2];pc+=1
 b[h[0]]=p;zh^=Z[p+2][h[0]];ps+=T[p+2][h[0]]
def V(b,v):return sum(W if abs(b[x])==2 else 100 for x in v[1])
def O(b,s,d,a,e,l,q):
 global nn
 nn+=1
 if nn>bd:raise X
 if q>=40:return 0
 k=zh^(0 if s==1 else I);n=tt.get(k);t=None
 if n:
  if n[0]>=d:
   if n[2]==0:return n[1]
   if n[2]==1 and n[1]>a:a=n[1]
   elif n[2]==2 and n[1]<e:e=n[1]
   if a>=e:return n[1]
  t=n[3]
 if d<=0:
  t=(mt+ps+int(mt*(24-pc)/96))*s
  if t>=e:return e
  if t>a:a=t
  v=F(b,s)
  if not v:
   if any(p*s>0 and any(S[i][d]>=0 and b[S[i][d]]==0 for d in D[p+2])for i,p in enumerate(b)):return a
   return -E+l
  v.sort(key=lambda x:-V(b,x))
 else:
  v,w=M(b,s)
  if not v:return -E+l
  z=ki.get(l,());y=0 if s==1 else 1024
  def K(v):
   if v[1]:return 100000+V(b,v)*10+(500 if abs(b[v[0][0]])==1 and(v[0][-1]>27 if s==1 else v[0][-1]<4)else 0)
   x=v[0][0]*32+v[0][-1]
   if x in z:return 40000
   return hi[y+x]
  v.sort(key=K,reverse=True)
 a0=a;f=a if d<=0 else-E-1;g=v[0]
 for x in v:
  u=A(b,x,s);r=-O(b,-s,d-1,-e,-a,l+1,0 if x[1]else q+1);U(b,x,s,u)
  if r>f:f=r;g=x
  if r>a:a=r
  if a>=e:
   if d>0 and not x[1]:
    j=x[0][0]*32+x[0][-1]
    if j not in z:ki[l]=(j,)+z[:1]
    hi[y+j]+=d*d
   break
 o=(f>=e)+(f<=a0)*2
 tt[k]=(d,f,o,g)
 return e if d<=0 and f>=e else f
def R(b,s,q=0):
 global nn,tt,ki,bd
 v,w=M(b,s)
 if len(v)==1:return v[0]
 if w:v.sort(key=lambda x:-V(b,x))
 nn=0;tt={};ki={};bd=min(26000,16000+(24-pc)*500);f=v[0]
 try:
  for d in range(1,13):
   g=None;r=-E-1;a=-E-1
   for x in v:
    u=A(b,x,s);o=-O(b,-s,d-1,-E,-a,1,0 if x[1]else q+1);U(b,x,s,u)
    if o>r:r=o;g=x
    if o>a:a=o
   f=g;v.remove(f);v.insert(0,f)
 except X:pass
 return f
def Y(o,g):
 global mt,ps,pc,zh
 f=o.split();b=[[0,1,2,-1,-2][".bBwW".index(c)]for c in f[0]];s=1 if f[1]=="b" else-1;q=int(f[2])
 mt=ps=pc=zh=0
 for i,p in enumerate(b):
  if p:ps+=T[p+2][i];mt+=G[p+2];pc+=1;zh^=Z[p+2][i]
 m=R(b,s,q);v="".join("abcdefgh"[Q[i][1]]+str(Q[i][0]+1)for i in m[0])
 return v if v in g else g[0]
def p(a,o):
 with urlopen(EU+a,json.dumps(o).encode())as y:return json.loads(y.read())
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":g=p("/move",{"game":g["game"],"move":Y(g["position"],g["legal_moves"])})
