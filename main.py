import json,os,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or exit()
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];N=[];Q={}
for s in range(32):
 r=s>>2;f=((s&3)<<1)|(r&1);n="abcdefgh"[f]+str(r+1);N.append(n);Q[n]=s
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  u,v=r+x,f+y
  if 0<=u<8 and 0<=v<8:
   S[s][d]=u*4+(v>>1);u+=x;v+=y
   if 0<=u<8 and 0<=v<8:J[s][d]=u*4+(v>>1)
V={'.':0,'b':1,'B':2,'w':5,'W':6}
A0=[0,6,12,22,36,55,80,0];M=[0]*32;K=[0]*32
for s in range(32):
 r=s>>2;f=((s&3)<<1)|(r&1)
 M[s]=A0[r]+(14 if r==0 else 0)+(-10 if f in(0,7) else 6 if f in(3,4) else 0)
 K[s]=(-10 if f in(0,7) else 8 if 2<r<5 and 2<f<5 else 0)
def G(b,t):
 c=[]
 for s in range(32):
  p=b[s]
  if p and (p<5)==t:H(b,s,p,[s],c)
 if c:return c
 o=[]
 for s in range(32):
  p=b[s]
  if p and (p<5)==t:
   k=p in(2,6)
   for d in (range(4) if k else range(2) if p<5 else range(2,4)):
    q=S[s][d]
    if q>=0 and not b[q]:o.append((s,q))
 return o
def H(b,s,p,l,o):
 k=p in(2,6);z=p<5;g=0
 for d in (range(4) if k else range(2) if z else range(2,4)):
  m=S[s][d];q=J[s][d]
  if m<0 or q<0:continue
  x=b[m]
  if not x or (x<5)==z or b[q]:continue
  g=1;b[s]=0;b[m]=0;b[q]=p
  if not k and ((z and q>>2==7) or (not z and q>>2==0)):o.append(tuple(l+[q]))
  else:
   n=len(o);H(b,q,p,l+[q],o)
   if len(o)==n:o.append(tuple(l+[q]))
  b[s]=p;b[m]=x;b[q]=0
def D(b,m):
 p=b[m[0]];b[m[0]]=0
 for x,y in zip(m,m[1:]):
  if abs((x>>2)-(y>>2))==2:b[S[x][J[x].index(y)]]=0
 q=m[-1]
 if p==1 and q>>2==7:p=2
 elif p==5 and q>>2==0:p=6
 b[q]=p
def E(b):
 s=0
 for i,p in enumerate(b):
  if p:
   if p<5:s+=(100 if p==1 else X)+(M[i] if p==1 else K[i])
   else:
    j=31-i;s-=(100 if p==5 else X)+(M[j] if p==5 else K[j])
 return s
B=12000;X=200;Z=0;T={}
def F(b,t,d,a,e):
 global Z
 Z+=1
 if Z>B:return None
 k=bytes(b)+b'1' if t else bytes(b)+b'0';v=T.get(k);m0=v[3] if v else None
 if v and v[0]>=d:
  x=v[1]
  if v[2]==0 or v[2]<0 and x<=a or v[2]>0 and x>=e:return x
 m=G(b,t)
 if not m:return -9999
 if d<=0 and abs((m[0][1]>>2)-(m[0][0]>>2))!=2:
  x=E(b);return (x if t else -x)+8
 a0=a
 if m0 in m:m.remove(m0);m.insert(0,m0)
 else:m.sort(key=len,reverse=True)
 v=-99999;m0=m[0]
 for q in m:
  n=b[:];D(n,q);x=F(n,not t,d-1 if d>0 else 0,-e,-a)
  if x is None:return None
  x=-x
  if x>v:v=x;m0=q
  if v>a:a=v
  if a>=e:break
 u=0 if v>a0 and v<e else(-1 if v<=a0 else 1);T[k]=(d,v,u,m0)
 return v
def C(p,l,b=0):
 global Z,B
 if b:B=b
 if len(l)<2:return l[0]
 z=p.split();b=[V[x] for x in z[0]];t=z[1]=='b'
 m=[tuple(Q[x[i:i+2]] for i in range(0,len(x),2)) for x in l]
 Z=0;T.clear();r=m[0]
 for d in range(1,99):
  x=-99999;c=m[0];bad=0
  for q in m:
   n=b[:];D(n,q);v=F(n,not t,d-1,-99999,-x)
   if v is None:bad=1;break
   v=-v
   if v>x:
    if x>-99999:
     v=F(n,not t,d-1,-99999,99999)
     if v is None:bad=1;break
     v=-v
    x=v;c=q
  if bad:break
  r=c;m.remove(c);m.insert(0,c)
  if x>9000:break
 return ''.join(N[s] for s in r)
def P(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r) as f:return json.load(f)
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 c=0
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"],12000 if c<25 else 8000 if c<45 else 5000)})
  c+=1
