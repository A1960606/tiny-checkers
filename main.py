# tiny-checkers: fixed node budget, never clock based
import json, os, urllib.request

U = os.environ.get("MAKEFUN_ENV_URL") or exit()
S = [[-1]*4 for _ in range(32)]; J = [[-1]*4 for _ in range(32)]
N = []; Q = {}; MID = [-1]*1024
M = [0]*32; K = [0]*32
for s in range(32):
 r = s>>2; f = ((s&3)<<1)|(r&1)
 nm = "abcdefgh"[f]+str(r+1); N.append(nm); Q[nm] = s
 M[s] = [0,6,12,22,36,55,80,0][r]+(14 if r==0 else 0)+(-10 if f in (0,7) else 6 if f in (3,4) else 0)
 K[s] = -10 if f in (0,7) else 8 if 2<r<5 and 2<f<5 else 0
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  u,v = r+x,f+y
  if 0<=u<8 and 0<=v<8:
   S[s][d] = u*4+(v>>1); u += x; v += y
   if 0<=u<8 and 0<=v<8:
    J[s][d] = u*4+(v>>1); MID[s*32+J[s][d]] = S[s][d]
V = {'.':0,'b':1,'B':2,'w':5,'W':6}
MN = 0

def G(b, t):
 c = []; o = []
 for s in range(32):
  p = b[s]
  if p and (p < 5) == t:
   H(b, s, p, [s], c)
   for d in (range(4) if p in (2, 6) else range(2) if p < 5 else range(2, 4)):
    q = S[s][d]
    if q >= 0 and not b[q]: o.append((s, q))
 return c or o

def H(b, s, p, l, o):
 k = p in (2, 6); z = p < 5
 for d in (range(4) if k else range(2) if z else range(2, 4)):
  m = S[s][d]; q = J[s][d]
  if m < 0 or q < 0 or not b[m] or (b[m] < 5) == z or b[q]:
   continue
  x = b[m]; b[s] = 0; b[m] = 0; b[q] = p
  if not k and q >> 2 == (7 if z else 0): o.append(tuple(l + [q]))
  else:
   n = len(o); H(b, q, p, l + [q], o)
   if len(o) == n:
    o.append(tuple(l + [q]))
  b[s] = p; b[m] = x; b[q] = 0

def D(b, m):
 p = b[m[0]]; b[m[0]] = 0
 for i in range(1, len(m)):
  c = MID[m[i - 1] * 32 + m[i]]
  if c >= 0:
   b[c] = 0
 q = m[-1]
 if p == 1 and q >> 2 == 7: p = 2
 elif p == 5 and q >> 2 == 0: p = 6
 b[q] = p

def E(b):
 s = n = bm = wm = 0
 for i, p in enumerate(b):
  if p:
   n += 1; v = 100 if p in (1, 5) else 200
   if p < 5:
    bm += v; s += v + (M[i] if p == 1 else K[i])
   else:
    wm += v; s -= v + (M[31 - i] if p == 5 else K[31 - i])
 s += (bm - wm) * (24 - n) // 24
 return s


B = 9000; Z = 0; T = {}; Hh = [0] * 1024
def F(b, t, d, a, e):
 global Z
 Z += 1
 if Z > B:
  return None
 k=bytes(b+[48+t]); tv=T.get(k); m0=tv[3] if tv else None
 if tv and tv[0] >= d and (tv[2] == 0 or tv[2] < 0 and tv[1] <= a or tv[2] > 0 and tv[1] >= e):
  return tv[1]
 m = G(b, t)
 if not m: return -9999
 if d <= 0 and len(m[0]) < 3:
  x = E(b); return (x if t else -x) + 8
 a0 = a
 if m0 in m:
  m.remove(m0)
  m.insert(0, m0)
 elif len(m[0]) > 2:
  m.sort(key=len, reverse=True)
 else:
  m.sort(key=lambda q: Hh[q[0] * 32 + q[-1]], reverse=True)
 v = -99999; m0 = m[0]
 for q in m:
  n = b[:]; D(n, q)
  x = F(n, not t, d - 1 if d > 0 else 0, -e, -a)
  if x is None: return None
  x = -x
  if x > v: v = x; m0 = q
  if v > a: a = v
  if a >= e: Hh[q[0] * 32 + q[-1]] += 1 + d * d; break
 T[k] = (d, v, 0 if a0 < v < e else (-1 if v <= a0 else 1), m0)
 return v
def C(p, l):
 global Z, B, MN
 if len(l) < 2: return l[0]
 MN += 1; B = 18000 if MN <= 25 else 13000 if MN <= 45 else 9000
 z = p.split(); b = [V[x] for x in z[0]]; t = z[1] == 'b'
 m = [tuple(Q[a + b2] for a, b2 in zip(x[::2], x[1::2])) for x in l]
 Z = 0; T.clear()
 idx = list(range(len(m))); sc = [0] * len(m)
 r = m[0]
 for d in range(1, 99):
  idx.sort(key=lambda i: -sc[i])
  a = -99999; bi = idx[0]; bad = 0
  for j, i in enumerate(idx):
   q = m[i]
   n = b[:]; D(n, q)
   x = F(n, not t, d - 1, -99999 if j == 0 else -a - 1, 99999 if j == 0 else -a)
   if x is None: bad = 1; break
   x = -x
   if j and x > a:
    y = F(n, not t, d - 1, -99999, -x)
    if y is None: bad = 1; break
    x = -y
   sc[i] = x
   if x > a: a = x; bi = i
   if a > 9000: break
  if bad: break
  r = m[bi]
  if a > 9000: break
 return ''.join(N[s] for s in r)
def P(p, b):
 r = urllib.request.Request(U + p, data=json.dumps(b).encode(), headers={"content-type": "application/json"})
 with urllib.request.urlopen(r) as f:
  return json.load(f)


while 1:
 g = P("/game", {})
 if g["status"] == "done":
  break
 MN = 0
 while g["status"] == "your_move":
  g = P("/move", {"game": g["game"], "move": C(g["position"], g["legal_moves"])})
