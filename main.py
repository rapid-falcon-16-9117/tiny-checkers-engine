import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
ST=[-1]*128;JM=[-1]*128;P=[];Q=[]
for s in range(32):
 r=s>>2;f=(s&3)<<1|r&1
 P.append([0,0,2,4,7,11,16,0][r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+(r==0)*[0,0,8,0,4,0,8,0][f])
 Q.append(3*(min(f,7-f)+min(r,7-r))-6)
 for d,a,b in((0,1,-1),(1,1,1),(2,-1,-1),(3,-1,1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:ST[s*4+d]=x*4+y//2
for i in range(128):JM[i]=ST[ST[i]*4+(i&3)]if ST[i]>=0 else-1
N=tuple("abcdefgh"[f]+str(r+1)for r in range(8)for f in range(r&1,8,2))
C=(15<<28,15);M=100000;KV=165
def jp(a,b,k,f,l,o,t,x,c,p):
 y=0
 for d in range(f,l+1):
  w=JM[b*4+d]
  if w<0 or o>>w&1 or not t>>(u:=ST[b*4+d])&1:continue
  y=1;v=x|1<<u
  if not k and C[p]>>w&1:c.append(a|w<<5|1<<10|v<<11)
  else:jp(a,w,k,f,l,o&~(1<<u),t&~(1<<u),v,c,p)
 if not y and x:c.append(a|b<<5|x<<11)
def G(B,W,K,v):
 u,t=(B,W)if v==0 else(W,B);o=B|W;c=[];f=0 if v==0 else 2;m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;k=K>>s&1;jp(s,s,k,0 if k else f,3 if k else f+1,o^l,t,0,c,v)
 if c:return c
 m=u
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;k=K>>s&1;g=0 if k else f
  for d in range(g,4 if k else f+2):
   w=ST[s*4+d]
   if w>=0 and not o>>w&1:c.append(s|w<<5|(1<<10 if not k and C[v]>>w&1 else 0))
 return c
def D(B,W,K,v,m):
 f=m&31;t=m>>5&31;x=m>>11
 if v==0:B^=1<<f|1<<t;W&=~x
 else:W^=1<<f|1<<t;B&=~x
 K&=~x
 if m>>10&1:K|=1<<t
 elif K>>f&1:K^=1<<f|1<<t
 return B,W,K,v^1
def V(m,K):
 c=m>>11;v=0
 while c:
  l=c&-c;s=l.bit_length()-1;c^=l;v+=KV if K>>s&1 else 100
 return v
def Ev(B,W,K):
 a=p=0
 for m,s in((B,1),(W,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;k=K>>q&1;z=q if s>0 else 31-q;a+=s*(KV if k else 100);p+=s*(Q[z] if k else P[z])
 return a+p+a*(24-(B|W).bit_count())//96
class A(Exception):pass
n=0;N=16000;T={};L={};H={}
def Y(s,p,d):return s+d*p*(s>M-1000)-d*p*(s<-M+1000)
def S(B,W,K,v,q,g,d,a,b,p):
 global n;n+=1
 if n>N:raise A
 if q>=40:return 0
 m=G(B,W,K,v)
 if not m:return -M+p
 if g+p>=400:return 0
 if d<=0:
  e=Ev(B,W,K);e=e if v==0 else -e
  if e>=b:return b
  if e>a:a=e
  if not m[0]>>11:return a
  m.sort(key=lambda x:-V(x,K))
  o=-M-1;w=a
  for x in m:
   B2,W2,K2,v2=D(B,W,K,v,x)
   sc=-S(B2,W2,K2,v2,0,g,d-1,-b,-w,p+1)
   if sc>o:o=sc
   if sc>w:w=sc
   if w>=b:break
  return max(o,a)
 k=(B,W,K,v,q);e=T.get(k);t=-1
 if e and e[0]>=d:
  _,f,sc,y=e;sc=Y(sc,p,-1);t=y
  if f==1:return sc
  if f==2 and sc>=b:return sc
  if f==3 and sc<=a:return sc
  if f==2:a=max(a,sc)
  elif f==3:b=min(b,sc)
 m.sort(key=lambda x:-(1<<28 if x==t else 1000+V(x,K) if x>>11 else H.get((v,x&31,x>>5&31),0)+(500 if L.get((p,v))==x else 0)))
 o=-M-1;y=-1;w=a
 for x in m:
  B2,W2,K2,v2=D(B,W,K,v,x)
  sc=-S(B2,W2,K2,v2,0 if x>>11 else q+1,g,d-1,-b,-w,p+1)
  if sc>o:o,y=sc,x
  if sc>w:w=sc
  if w>=b:
   if d>0 and not x>>11:L[(p,v)]=x;H[(v,x&31,x>>5&31)]=H.get((v,x&31,x>>5&31),0)+d*d
   break
 T[k]=(d,3 if o<=a else 2 if o>=b else 1,Y(o,p,1),y)
 return o
def R(B,W,K,v,q,g):
 global n;m=G(B,W,K,v)
 if len(m)==1:return m[0]
 b=m[0]
 for k in range(1,13):
  n=0
  try:
   x=-M-1;y=b;a=-M
   for mv in m:
    B2,W2,K2,v2=D(B,W,K,v,mv)
    sc=-S(B2,W2,K2,v2,0 if mv>>11 else q+1,g,k-1,-M,-a,1)
    if sc>x:x,y=sc,mv
    if sc>a:a=sc
   b=y
   if x>M-200:break
  except A:break
 return b
def Pp(p,b):
 with u.urlopen(u.Request(E+p,data=json.dumps(b).encode()))as x:return json.load(x)
def U(t):
 a,b_,c=t.split();B=W=K=0
 for i,ch in enumerate(a):
  if ch!='.':
   z=1<<i
   if ch in'bB':B|=z
   else:W|=z
   if ch.isupper():K|=z
 return B,W,K,0 if b_=='b' else 1,int(c)
def Tx(m,l):
 f=m&31;t=m>>5&31;x=m>>11
 for s in l:
  p=[(int(s[i+1])-1)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)]
  if p[0]==f and p[-1]==t and sum(1<<((u+w)//2+((u>>2)&1))for u,w in zip(p,p[1:])if abs((u>>2)-(w>>2))==2)==x:return s
 return l[0]
t=0
while 1:
 g=Pp("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,v,q=U(g["position"])
  N=16000
  if t>1100:N=4000
  elif t>800:N=8000
  if g["plies"]>250:N//=2
  g=Pp("/move",{"game":g["game"],"move":Tx(R(B,W,K,v,q,g["plies"]),g["legal_moves"])})
  t+=1
