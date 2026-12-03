import json,os,sys,urllib.request as u,urllib.error as w
V=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh";Q=[""]*32;R=[0]*32;G=[0]*32
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);R[i]=r;G[i]=f;Q[i]=F[f]+str(r+1)
D=(1,1,-1,-1);E=(1,-1,1,-1);N=[[-1]*4 for _ in range(32)]
for i in range(32):
 for d in range(4):
  r=R[i]+D[d];f=G[i]+E[d]
  if 0<=r<8 and 0<=f<8:N[i][d]=(r<<2)+((f-(r&1))>>1)
BUD=12000;C=0;T={}
class Z(Exception):pass
def P(o):
 x=o.split();b=[0,0,0,0]
 for i,ch in enumerate(x[0]):
  if ch!=".":b["bBwW".index(ch)]|=1<<i
 return b,0 if x[1]=="b" else 1,int(x[2])
def J(b,s,q,k,p,c,o):
 m=b[(1-s)*2]|b[(1-s)*2+1];a=b[0]|b[1]|b[2]|b[3];f=0
 for d in ((0,1,2,3) if k else ((0,1) if s==0 else (2,3))):
  x=N[q][d]
  if x<0 or not (m>>x)&1:continue
  l=N[x][d]
  if l<0 or (a>>l)&1:continue
  f=1;n=b[:];n[s*2+k]=(n[s*2+k]&~(1<<q))|(1<<l)
  if (b[(1-s)*2]>>x)&1:n[(1-s)*2]&=~(1<<x)
  else:n[(1-s)*2+1]&=~(1<<x)
  if not k and ((s==0 and R[l]==7) or (s==1 and R[l]==0)):
   n[s*2]&=~(1<<l);n[s*2+1]|=1<<l;o.append((p+(l,),c+(x,)));continue
  J(n,s,l,k,p+(l,),c+(x,),o)
 if not f and c:o.append((p,c))
def M(b,s):
 z=b[s*2]|b[s*2+1];c=[];t=z
 while t:
  y=t&-t;q=y.bit_length()-1;t^=y;J(b,s,q,(b[s*2+1]>>q)&1,(q,),(),c)
 if c:return c,1
 o=[];a=b[0]|b[1]|b[2]|b[3];t=z
 while t:
  y=t&-t;q=y.bit_length()-1;t^=y;k=(b[s*2+1]>>q)&1
  for d in ((0,1,2,3) if k else ((0,1) if s==0 else (2,3))):
   l=N[q][d]
   if l>=0 and not (a>>l)&1:o.append(((q,l),()))
 return o,0
def A(b,s,p,c):
 n=b[:];a=p[0];e=p[-1];k=(b[s*2+1]>>a)&1;n[s*2+k]=(n[s*2+k]&~(1<<a))|(1<<e)
 if not k and ((s==0 and R[e]==7) or (s==1 and R[e]==0)):
  n[s*2]&=~(1<<e);n[s*2+1]|=1<<e
 for x in c:
  if (b[(1-s)*2]>>x)&1:n[(1-s)*2]&=~(1<<x)
  else:n[(1-s)*2+1]&=~(1<<x)
 return n
def V(b,s):
 v=0
 for i in range(4):
  t=b[i]
  while t:
   y=t&-t;q=y.bit_length()-1;t^=y;o=i//2
   if i%2:w=130+(3-abs(G[q]-3))+(3-abs(R[q]-3))
   else:w=100+(R[q] if o==0 else 7-R[q])*5+(4 if 2<=G[q]<=5 else 0)+(4 if R[q]==(0 if o==0 else 7) else 0)
   v+=w if o==s else -w
 return v+3
def O(b,s,m,c,t):
 def k(z):
  p,a=z
  if c:
   v=0
   for x in a:v+=130 if (b[(1-s)*2+1]>>x)&1 else 100
   return (-len(a),-v,p)
  return (0,-(R[p[-1]] if s==0 else 7-R[p[-1]]),p)
 m=sorted(m,key=k)
 if t is not None and t in m:m.remove(t);m.insert(0,t)
 return m
def S(b,s,d,a,y,p,q,n):
 global C
 C+=1
 if C>BUD:raise Z
 if q>=40:return 0
 K=(b[0],b[1],b[2],b[3],s);e=T.get(K) if d>0 else None;t=None
 if e and e[0]>=d:
  _,v,f,t=e
  if f==0:return v
  if f==1 and v>a:a=v
  elif f==2 and v<y:y=v
  if a>=y:return v
 o=a;m,c=M(b,s)
 if not m:return -100000+p
 if n>=400:return 0
 if d<=0:
  v=V(b,s)
  if v>=y:return y
  if v>a:a=v
  if p>24 or not c:return a
 g=-10**9;h=None
 for z in O(b,s,m,c,t):
  w=A(b,s,z[0],z[1]);v=-S(w,1-s,d-1,-y,-a,p+1,0 if c else q+1,n+1)
  if v>g:g=v;h=z
  if v>a:
   a=v
   if a>=y:break
 if d>0:
  if len(T)>200000:T.clear()
  T[K]=(d,g,0 if o<g<y else (1 if g>=y else 2),h)
 return g
def H(o,l):
 global C
 b,s,q=P(o);m,c=M(b,s)
 if not m:return l[0]
 C=0;B=None
 try:
  for d in range(1,64):
   n=C;W=None;u=-10**9;a=-10**9
   for z in O(b,s,m,c,None):
    w=A(b,s,z[0],z[1]);v=-S(w,1-s,d-1,-10**9,-a,1,0 if c else q+1,1)
    if v>u:u=v;W=z
    if v>a:a=v
   if W is not None:B=W
   if C-n==0 or C>BUD:break
 except Z:pass
 if B is None:B=m[0]
 r="".join(Q[x] for x in B[0])
 if r in l:return r
 for z in O(b,s,m,c,None):
  r="".join(Q[x] for x in z[0])
  if r in l:return r
 return l[0]
def Y(p,y):
 r=u.Request(V+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as z:return json.load(z)
 except w.HTTPError as f:sys.exit(f"{p}: HTTP {f.code} {f.read().decode(errors='replace')}")
if __name__=="__main__":
 while 1:
  g=Y("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=Y("/move",{"game":g["game"],"move":H(g["position"],g["legal_moves"])})
