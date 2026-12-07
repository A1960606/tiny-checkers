import json, os, urllib.request as W

U = os.getenv("MAKEFUN_ENV_URL") or exit()
R = range(32); A = (0,1,2,3)
S, J = [[[-1]*4 for _ in R] for _ in (0,1)]
Q = {}; MID = [-1]*1024; M = [0]*32; K = [0]*32; RC = []
for s in R:
 r = s>>2; f = ((s&3)<<1)|(r&1)
 Q[chr(97+f)+str(r+1)] = s; RC.append((r,f))
 M[s] = (14,6,12,22,36,55,80,0)[r]+(-10,0,0,6,6,0,0,-10)[f]
 K[s] = -10 if f%7==0 else 8*(2<r<5 and 2<f<5)
 for d in A:
  x,y = 1-2*(d>1),2*(d&1)-1
  u,v = r+x,f+y
  if 0<=(u|v)<8:
   S[s][d] = m = u*4+(v>>1)
   u += x; v += y
   if 0<=(u|v)<8:
    J[s][d] = j = u*4+(v>>1); MID[s*32+j] = m
DR = (0,A[:2],A,0,0,A[2:],A); NAME = [*Q]
V = {".":0,"b":1,"B":2,"w":5,"W":6}
MN = 0

def G(b, t):
 c = []; o = []
 for s in R:
  p = b[s]
  if p and (p < 5) == t:
   H(b, s, p, (s,), c)
   if not c:
    for d in DR[p]:
     q = S[s][d]
     if q >= 0 and not b[q]: o.append((s, q))
 return (c or o, bool(c))

def H(b, s, p, l, o):
 z = p < 5
 for d in DR[p]:
  q = J[s][d]; m = S[s][d]
  if q >= 0 and not b[q] and b[m] and (b[m] < 5) != z:
   x = b[m]; b[s] = b[m] = 0; b[q] = p
   t = l + (q,); n = len(o)
   if p & 2 or q >> 2 != 7 * z: H(b, q, p, t, o)
   if len(o) == n: o.append(t)
   b[s] = p; b[m] = x; b[q] = 0

gen = lambda b, t: G(b, t)[0]

def D(b, m):
 p = b[m[0]]; b[m[0]] = 0
 for a, q in zip(m, m[1:]):
  c = MID[a*32+q]
  if c >= 0: b[c] = 0
 if p & 1 and q >> 2 == 7 * (p < 5): p += 1
 b[q] = p
do = D

def E(b):
 s = n = d = 0; L = [],[],[],[]
 for i, p in enumerate(b):
  if p:
   n += 1; k = p&2; z = p<5; v = 100+50*k; w = 2*z-1
   d += w*v; s += w*(v+(K if k else M)[i if z else 31-i])
   c = RC[i]; L[z].append(c)
   if k:
    L[z+2].append(c)
    s += w*(-14,-5,0,3,6)[sum(q>=0 and not b[q] for q in S[i])]
 s += d*(24-n)//24
 if d and n <= 10:
  z = d > 0; ak = L[z+2]; lk = L[3-z]; tg = lk or L[not z]
  if ak and tg:
   g = -4*sum(min(abs(a-c)+abs(x-y) for c,y in tg) for a,x in ak)
   if lk: g += 36 - 6*sum(abs(c-y) for c,y in lk)//len(lk)
   s += (2*z-1)*g
 return s

B = 9000; Z = 0; T = {}; Hh = [0]*1024; I = 99999; GH = set()

def F(b, t, d, a, e):
 global Z
 Z += 1
 if Z > B: return
 k = bytes(b + [t])
 if k in GH:
  v = (2*t-1)*E(b)
  return v - max(-60, min(60, v))
 tv = T.get(k); m0 = None
 if tv:
  td, ts, tf, m0 = tv
  if td >= d:
   if not tf: return ts
   if tf > 0: a = max(a, ts)
   else: e = min(e, ts)
   if a >= e: return ts
 m, cap = G(b, t)
 if not m: return -9999 - d
 if d <= 0 and not cap:
  return (2*t-1)*E(b)+8
 a0 = a
 if len(m) > 1:
  m.sort(key=len if cap else lambda q: Hh[q[0]*32+q[-1]], reverse=True)
  if m0 in m: m.remove(m0); m.insert(0, m0)
 v = -I; m0 = m[0]; nd = d - (d > 0)
 for i, q in enumerate(m):
  n = b[:]; D(n, q)
  x = F(n, not t, nd, -a-1 if i else -e, -a)
  if i and x != None and a < -x < e:
   x = F(n, not t, nd, -e, -a)
  if x is None: return
  x = -x
  if x > v: v = x; m0 = q; a = max(a, v)
  if a >= e:
   if not cap: Hh[q[0]*32+q[-1]] += 1 + d * d
   break
 if not tv or d >= td:
  T[k] = (d, v, (v >= e) - (v <= a0), m0)
 return v

def C(p, l):
 global Z, B, MN
 if len(l) < 2: return l[0]
 MN += 1; B = (9,13,18)[(MN<=25)+(MN<=45)]*1000
 z = p.split(); b = [V[x] for x in z[0]]; t = z[1] == "b"
 ms = [[0, tuple(Q[x[i:i+2]] for i in range(0,len(x),2)), x] for x in l]
 GH.add(bytes(b+[t]))
 Z = 0; T.clear(); Hh[:] = [x>>1 for x in Hh]; r = l[0]
 for d in range(1, 99):
  ms.sort(key=lambda u: -u[0])
  a = -I; br = ms[0][2]
  for j, u in enumerate(ms):
   n = b[:]; D(n, u[1])
   x = F(n, not t, d - 1, -a-1 if j else -I, -a)
   if j and x != None and -x > a:
    x = F(n, not t, d - 1, -I, -a)
   if x is None: return r
   x = -x
   u[0] = x
   if x > a: a = x; br = u[2]
   if a > 9000: return br
  r = br
 return r

def P(p, b):
 r = W.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})
 with W.urlopen(r) as f: return json.load(f)

while (g := P("/game", {}))["status"] != "done":
 MN = 0; Hh[:] = [0]*1024; GH.clear()
 while g["status"] == "your_move":
  g = P("/move", {"game":g["game"],"move":C(g["position"],g["legal_moves"])})
