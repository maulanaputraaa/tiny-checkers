import json,os,urllib.request as q
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
N=0;NB=20000;T={};H={};K={}
A=Exception
def post(p,b):
 r=q.Request(U+p,data=json.dumps(b).encode())
 with q.urlopen(r) as x:return json.load(x)
def pt(m):return tuple((ord(m[i])-97-(int(m[i+1])-1)%2)//2+(int(m[i+1])-1)*4 for i in range(0,len(m),2))
def _n(r,p,up,rt):
 if up:
  if r==7:return -1
  if rt:return (r+1)*4+p if r%2==0 else (r+1)*4+p+1 if p<3 else -1
  return (r+1)*4+p-1 if r%2==0 and p>0 else (r+1)*4+p if r%2 else -1
 if r==0:return -1
 if rt:return (r-1)*4+p if r%2==0 else (r-1)*4+p+1 if p<3 else -1
 return (r-1)*4+p-1 if r%2==0 and p>0 else (r-1)*4+p if r%2 else -1
UR=[];UL=[];DR=[];DL=[]
for i in range(32):
 r,p=i//4,i%4
 UR.append(_n(r,p,1,1));UL.append(_n(r,p,1,0));DR.append(_n(r,p,0,1));DL.append(_n(r,p,0,0))
DT=[0,(UR,UL),(UR,UL,DR,DL),(DR,DL),(UR,UL,DR,DL)]
def jmp(B,s,v,path,out):
 a=0
 for t in DT[v]:
  m=t[s]
  if m<0:continue
  e=B[m]
  if not e or e//3==v//3:continue
  l=t[m]
  if l<0 or B[l]:continue
  a=1;B[m]=0;B[s]=0;B[l]=v
  if v==1 and l>=28 or v==3 and l<4:out.append(path+(l,))
  elif not jmp(B,l,v,path+(l,),out):out.append(path+(l,))
  B[l]=0;B[s]=v;B[m]=e
 return a
def gen(B,w):
 c=[]
 for s in range(32):
  v=B[s]
  if v==w or v==w+1:jmp(B,s,v,(s,),c)
 if c:return c
 m=[]
 for s in range(32):
  v=B[s]
  if v!=w and v!=w+1:continue
  for t in DT[v]:
   x=t[s]
   if x>=0 and not B[x]:m.append((s,x))
 return m
def app(B,p):
 v=B[p[0]];c=[]
 B[p[0]]=0
 for a,b in zip(p,p[1:]):
  if b//4-a//4 in (2,-2):
   k=(a+b+((a//4)&1))//2;c.append((k,B[k]));B[k]=0
 cr=v==1 and p[-1]>=28 or v==3 and p[-1]<4
 B[p[-1]]=v+1 if cr else v
 return v,c,cr
def un(B,p,u):
 v,c,cr=u;B[p[-1]]=0
 for k,x in c:B[k]=x
 B[p[0]]=v
def ev(B):
 s=0;n=0
 for i,v in enumerate(B):
  r=i//4;c=2 if i%4 in(1,2)else 0
  if v==1:s+=100+r*4+c+(3 if r==0 else 0);n+=1
  elif v==2:s+=175+(4 if i in(9,10,13,14,17,18,21,22)else 0);n+=1
  elif v==3:s-=100+(7-r)*4+c+(3 if r==7 else 0);n+=1
  elif v==4:s-=175+(4 if i in(9,10,13,14,17,18,21,22)else 0);n+=1
 return s+s*(24-n)//64
def ok(m,w,bm,kl):
 j=len(m)-1 if abs(m[1]-m[0])>5 else 0
 cr=1 if w==1 and m[-1]>=28 or w==3 and m[-1]<4 else 0
 return(0 if m==bm else 1,-j,-cr,-(m==kl),-H.get((w,m[0],m[1]),0))
def srch(B,w,d,a,b,pl):
 global N
 N+=1
 if N>NB:raise A
 k=(bytes(B),w)
 e=T.get(k)
 if e and e[0]>=d and(e[1]==0 or e[1]==1 and e[2]>=b or e[1]==2 and e[2]<=a):return e[2]
 ms=gen(B,w)
 if not ms:return-99999+pl
 a0=a
 if d<=0:
  s=(ev(B)if w==1 else-ev(B))+4
  if s>=b:return s
  if s>a:a=s
  if abs(ms[0][1]-ms[0][0])<6:return s
 ms.sort(key=lambda m:ok(m,w,e[3]if e else None,K.get(pl)))
 bs=-10**9;bm=None
 for i,m in enumerate(ms):
  u=app(B,m)
  try:
   q=d-1-(i>2 and d>2 and abs(m[1]-m[0])<6)
   if i:s=-srch(B,4-w,q,-a-1,-a,pl+1)
   else:s=-srch(B,4-w,d-1,-b,-a,pl+1)
   if i and a<s<b:s=-srch(B,4-w,d-1,-b,-a,pl+1)
  finally:un(B,m,u)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=b:
   if d>0:H[(w,m[0],m[1])]=H.get((w,m[0],m[1]),0)+d*d
   if abs(m[1]-m[0])<6:K[pl]=m
   T[k]=(d,1,bs,bm)
   return bs
 T[k]=(d,2 if bs<=a0 else 0,bs,bm)
 return bs
def root(B,w,ms):
 global N
 if len(ms)==1:return ms[0]
 N=0;best=ms[0];ps=0
 for d in range(1,40):
  try:
   a=-10**9;bb=None;bs=-10**9
   ms.sort(key=lambda m:ok(m,w,best,None))
   lo=ps-40 if d>2 else -10**9;hi=ps+40 if d>2 else 10**9
   a=lo
   for m in ms:
    u=app(B,m)
    try:s=-srch(B,4-w,d-1,-hi,-a,1)
    finally:un(B,m,u)
    if s>bs:bs=s;bb=m
    if s>a:a=s
   if bs<=lo or bs>=hi:
    a=-10**9;bb=None;bs=-10**9
    for m in ms:
     u=app(B,m)
     try:s=-srch(B,4-w,d-1,-10**9,-a,1)
     finally:un(B,m,u)
     if s>bs:bs=s;bb=m
     if s>a:a=s
   best=bb;ps=bs
  except A:break
 return best
def parse(p):
 s=p.split();return [".bBwW".index(c)for c in s[0]],1 if s[1]=="b" else 3
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,w=parse(g["position"])
  legal=[pt(m)for m in g["legal_moves"]]
  mv=root(B,w,legal)
  g=post("/move",{"game":g["game"],"move":"".join(F[(s%4)*2+(s//4)%2]+str(s//4+1)for s in mv)})
