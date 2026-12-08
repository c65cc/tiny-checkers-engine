import os
from json import loads,dumps
from threading import Thread
from http.client import HTTPConnection as A,HTTPSConnection as B
from http.server import BaseHTTPRequestHandler as R,ThreadingHTTPServer as W
from urllib.parse import urlparse as u
MT=100000;KV=175;BG=25000
SN=[chr(97+(i%4)*2+(i//4&1))+str(i//4+1) for i in range(32)]
D=((1,1),(-1,1),(1,-1),(-1,-1))
AJ=[];JJ=[]
for i in range(32):
 f=(i%4)*2+(i//4&1);r=i//4
 AJ.append(tuple((r+e)*4+(f+d)//2 if 0<=f+d<8 and 0<=r+e<8 else -1 for d,e in D))
 JJ.append(tuple((r+2*e)*4+(f+2*d)//2 if 0<=f+2*d<8 and 0<=r+2*e<8 else -1 for d,e in D))
PM=[100+3*(i//4) for i in range(32)]
PN=[PM[31-i] for i in range(32)]
def bs(x):
 r=[]
 while x: r.append((x&-x).bit_length()-1);x&=x-1
 return r
def sm(x,t):
 s=0
 while x: s+=t[(x&-x).bit_length()-1];x&=x-1
 return s
def jf(s,M,K,m,k,g,bl,pa,cp,ou):
 oc=M|K|m|k;an=False
 for d in (0,1,2,3) if g else ((0,1) if bl else (2,3)):
  a=AJ[s][d];t=JJ[s][d]
  if a>=0 and t>=0 and (m|k)>>a&1 and not oc>>t&1:
   an=True;z=1<<a;em=m&~z;ek=k&~z
   if g: nk=K^(1<<s)^(1<<t);nm=M
   else:
    nm=M^(1<<s)
    if (bl and t>=28) or (not bl and t<4): ou.append((pa+(t,),cp|z));continue
    nm|=1<<t;nk=K
   jf(t,nm,nk,em,ek,g,bl,pa+(t,),cp|z,ou)
 if not an and len(pa)>1: ou.append((pa,cp))
def G(M,K,m,k,bl):
 ou=[];oc=M|K|m|k
 for s in bs(M): jf(s,M,K,m,k,0,bl,(s,),0,ou)
 for s in bs(K): jf(s,M,K,m,k,1,bl,(s,),0,ou)
 if ou: return ou
 for P,ds in ((M,(0,1) if bl else (2,3)),(K,(0,1,2,3))):
  for s in bs(P):
   for d in ds:
    t=AJ[s][d]
    if t>=0 and not oc>>t&1: ou.append(((s,t),0))
 return ou
def ev(M,K,m,k,bl):
 a,b=(PM,PN) if bl else (PN,PM)
 return sm(M,a)-sm(m,b)+KV*(K.bit_count()-k.bit_count())
def ap(M,K,m,k,bl,pa,cp):
 s=pa[0];e=pa[-1]
 if K>>s&1: K2=K^(1<<s)^(1<<e);M2=M
 else:
  M2=M^(1<<s)
  if (bl and e>=28) or (not bl and e<4): K2=K|(1<<e)
  else: M2|=1<<e;K2=K
 return m&~cp,k&~cp,M2,K2
class AB(Exception): pass
N=0;T={};RB=None
def st(k,d,f,v,mv):
 if len(T)>200000: T.clear()
 if abs(v)<MT-500: T[k]=(d,f,v,mv)
def S(M,K,m,k,bl,d,a,b,p):
 global N,RB
 N+=1
 if N>=BG: raise AB
 key=(M,K,m,k,bl);e=T.get(key)
 if e and e[0]>=d:
  if e[1]==0:
   if p==0: RB=e[3]
   return e[2]
  if e[1]==1 and e[2]>=b: return e[2]
  if e[1]==2 and e[2]<=a: return e[2]
 mv=G(M,K,m,k,bl)
 if not mv: return -MT+p
 if d<=0:
  v=ev(M,K,m,k,bl)
  if v>=b: return b
  if v>a: a=v
  mv=[x for x in mv if x[1]]
  if not mv: return a
 mv.sort(key=lambda x:(x!=(e[3] if e else 0),-x[1].bit_count()))
 bf=None;ao=a
 for pa,cp in mv:
  v=-S(*ap(M,K,m,k,bl,pa,cp),not bl,d-1,-b,-a,p+1)
  if v>=b: st(key,d,1,v,(pa,cp));return v
  if v>a: a=v;bf=(pa,cp)
 if p==0: RB=bf
 if bf: st(key,d,0 if a>ao else 2,a,bf)
 return a
def choose(M,K,m,k,bl):
 global N,RB
 mv=G(M,K,m,k,bl)
 if len(mv)==1: return mv[0],0
 bv=0;N=0
 for d in range(1,17):
  try: bv=S(M,K,m,k,bl,d,-MT-1,MT+1,0)
  except AB: break
 return RB,bv
def parse(pos):
 b,side,nc=pos.split();B=[0,0,0,0]
 for i,ch in enumerate(b):
  if ch!='.': B['bBwW'.index(ch)]|=1<<i
 return (*(B[2:]+B[:2] if side!='b' else B),side=='b')
V=u(os.environ.get('MAKEFUN_ENV_URL',''))
CN=B if V.scheme=='https' else A
cn=None
def call(p,o={}):
 global cn
 try:
  if cn is None: cn=CN(V.hostname,V.port or (443 if V.scheme=='https' else 80),timeout=8)
  cn.request('POST',p,dumps(o),{'Content-Type':'application/json'})
  return loads(cn.getresponse().read() or b'{}')
 except Exception: cn=None
 return {}
class H(R):
 def do_GET(self): self.send_response(200);self.end_headers()
sv=W(('0.0.0.0',0),H)
Thread(target=sv.serve_forever,daemon=True).start()
call('/register',{'port':sv.server_address[1]})
while 1:
 g=call('/game',{})
 if not g or g.get('status')=='done': break
 while g.get('status')=='your_move' and 'position' in g:
  try:
   M,K,m,k,bl=parse(g['position'])
   mv,bv=choose(M,K,m,k,bl)
   ms=''.join(SN[i] for i in mv[0])
   L=g.get('legal_moves') or [ms]
   if ms not in L: ms=L[0]
   r=call('/move',{'game':g['game'],'move':ms})
   g=r if r and 'position' in r else call('/game',{})
  except Exception:
   g=call('/game',{})
