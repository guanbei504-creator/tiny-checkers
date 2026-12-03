# Compact engine, hand-written (target <=4096 bytes as main.py).
import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
M=100000;V=135
A=[[-1]*4 for _ in range(64)];S=A[:32];J=A[32:]
I=[1<<i for i in range(32)]
P=[0]*32;Q=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=1-2*(d>1);b=2*(d&1)-1;x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+(y>>1)
 m=(21,32,16,29,21,14,13,0)[r]
 m+=6*(2<=r<=5 and 2<=f<=5)
 m-=3*(f in(0,7))
 if r==0:m+=31 if f in(2,6) else 40 if f==4 else 0
 P[q]=m;Q[q]=1*(min(f,7-f)+min(r,7-r))-1
T={};KL={};Z=[0,20000,0]
def po(h,b):
 q=R.Request(U+h,data=json.dumps(b).encode())
 try:
  with R.urlopen(q)as s:return json.load(s)
 except:sys.exit(1)
def nm(q):
 r=q>>2;return "abcdefgh"[(q&3)*2+(r&1)]+str(r+1)
def pp(s):
 a=s.split();B=W=K=0
 for i,c in enumerate(a[0]):
  if c!='.':
   if c in'bB':B|=I[i]
   else:W|=I[i]
   if c.isupper():K|=I[i]
 return B,W,K,a[1]!='b',int(a[2])
def gc(q,k,f,l,o,t,Ta,c,x,p,n):
 A=0
 for d in range(f,l+1):
  y=J[q][d]
  if y<0 or o&I[y]:continue
  v=S[q][d]
  if not t&I[v]:continue
  A=1;w=Ta|I[v];e=p|y<<(5*n)
  if not k and c&I[y]:x.append((e|n+1<<70,w,1))
  else:gc(y,k,f,l,o&~I[v],t&~I[v],w,c,x,e,n+1)
 if not A and Ta:x.append((p|n<<70,Ta,0))
def gm(B,W,K,s):
 u=B if s==0 else W;t=W if s==0 else B;o=u|t;c=15<<28 if s==0 else 15
 x=[];y=[];m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b;k=K&b;f=0 if k else 2*s;l=3 if k else 2*s+1
  gc(q,k,f,l,o&~b,t,0,c,x,q,1)
  for d in range(f,l+1):
   z=S[q][d]
   if z>=0 and not o&I[z]:y.append((q|z<<5|2<<70,0,not k and c&I[z]))
 return x or y
def ev(B,W,K,s):
 A=C=0;m=B
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  if K&b:A+=V;C+=Q[q]
  else:A+=100;C+=P[q]
 m=W
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  if K&b:A-=V;C-=Q[31-q]
  else:A-=100;C-=P[31-q]
 A+=C+int(A*(24-(B|W).bit_count())/672)
 return A if s==0 else-A
def Y(p):return p>>5*(p>>70)-5&31
def mk(B,W,K,s,v):
 p=v[0];f=p&31;t=Y(p);z=v[1]
 if s==0:B=B^I[f]|I[t];W&=~z
 else:W=W^I[f]|I[t];B&=~z
 K&=~z
 if K&I[f]:K=K^I[f]|I[t]
 elif v[2]:K|=I[t]
 return B,W,K
def sr(B,W,K,s,q,d,a,e,pl,g):
 Z[0]+=1
 if Z[0]>=Z[1]:Z[2]=1;return 0
 if q>=40 or g>=400:return 0
 vs=gm(B,W,K,s)
 if not vs:return-M+pl
 if d<=0 and not vs[0][1]:
  A=ev(B,W,K,s);return A-2*q if A>50 else A+2*q if A<-50 else A
 if len(vs)==1:
  v=vs[0];return-sr(*mk(B,W,K,s,v),s^1,0 if v[1] else q+1,d-1,-e,-a,pl+1,g+1)
 k=B|(W<<32)|(K<<64)|(s<<96)|(q<<97);y=T.get(k);tm=y and y[3]
 if y and y[0]>=d and(y[1]>=e if y[2]==1 else y[1]<=a if y[2]==2 else 1):return y[1]
 L=[]
 for v in vs:
  p,z,cr=v
  if tm and v[0]==tm[0]:n=10**9
  else:
   n=0
   if z:
    t=z;c=0
    while t:
     b=t&-t;t^=b;c+=V if K&b else 100
    n=10000+c
   if cr:n+=500
   f=p&31;t=Y(p)
   if(f,t)in KL.get(pl,()):n+=200
  L.append((-n,v))
 L.sort();b=-M-1;bv=L[0][1];a0=a
 for _,v in L:
  w=-sr(*mk(B,W,K,s,v),s^1,0 if v[1] else q+1,d-1,-e,-a,pl+1,g+1)
  if Z[2]:return 0
  if w>b:b=w;bv=v
  if w>a:a=w
  if a>=e:
   if not v[1] and not v[2]:
    f=v[0]&31;t=Y(v[0]);kl=KL.setdefault(pl,[])
    if(f,t)not in kl:kl.insert(0,(f,t));del kl[2:]
   break
 T[k]=(d,b,0 if a0<b<e else 1 if b>=e else 2,bv)
 return b
def rt(B,W,K,s,q,g,ra):
 vs=gm(B,W,K,s)
 if len(vs)==1:return vs[0]
 Z[1]=next((n for t,n in((1e2,2000),(700,5000),(1e3,9000),(1250,16000),(1400,24000))if ra<=t),32000)
 Z[0]=0;Z[2]=0;bv=vs[0]
 for d in range(1,13):
  L=[];a=-M-1
  for v in vs:
   w=-sr(*mk(B,W,K,s,v),s^1,0 if v[1] else q+1,d-1,-M-1,-a,1,g+1)
   if Z[2]:break
   L.append((w,v))
   if w>a:a=w
  else:
   L.sort(key=lambda x:-x[0]);vs=[v for _,v in L];bv=vs[0]
   if L[0][0]>=M-128:break
   continue
  break
 return bv
while 1:
 g=po("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,W,K,s,q=pp(g["position"])
  v=rt(B,W,K,s,q,g["plies"],g.get("opponent_rating")or 0)
  g=po("/move",{"game":g["game"],"move":"".join(nm((v[0]>>(5*i))&31)for i in range(v[0]>>70))})
