import json,os,sys,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
F="abcdefgh"
NM=[F[(i%4)*2+i//4%2]+str(i//4+1) for i in range(32)]
DR=[1,1,-1,-1];DF=[-1,1,-1,1];J=[];B=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;j=[];b=[]
 for d in range(4):
  a=r+DR[d];c=f+DF[d];e=r+2*DR[d];g=f+2*DF[d]
  x=a*4+(c-a%2)//2 if 0<=a<8 and 0<=c<8 else-1
  y=e*4+(g-e%2)//2 if 0<=e<8 and 0<=g<8 else-1
  b.append(x);j.append((x,y) if y>=0 else(-1,-1))
 J.append(j);B.append(b)
MR=[(7-i//4)*4+((7-((i%4)*2+i//4%2))-(7-i//4)%2)//2 for i in range(32)]
A=(0,0,2,4,7,11,16,0);VM=[];VK=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;v=A[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f in(0,7):v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 VM.append(v);VK.append(3*(min(f,7-f)+min(r,7-r))-6)
K=130;T={};KL={};NN=[0];NL=20000;GP=[0]
class O(Exception):pass
def R(p,l):return(p==1 and l>=28) or(p==3 and l<4)
def D(p):return range(4) if p%2==0 else(0,1) if p==1 else(2,3)
def U(b,i,p):
 o=[]
 for d in D(p):
  m,l=J[i][d]
  if m>=0 and b[m] and (b[m]<3)!=(p<3) and b[l]==0:
   if R(p,l):o.append(((i,l),(m,)))
   else:
    q=bytearray(b);q[i]=0;q[m]=0;q[l]=p;s=U(bytes(q),l,p)
    o+=[((i,)+a,(m,)+c) for a,c in s] if s else[((i,l),(m,))]
 return o
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s>0):c+=U(b,i,p)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s>0):
   for d in D(p):
    j=B[i][d]
    if j>=0 and b[j]==0:m.append(((i,j),()))
 return m
def Y(b,m):
 p,f=m;q=bytearray(b);v=q[p[0]];q[p[0]]=0
 for c in f:q[c]=0
 e=p[-1]
 if R(v,e):v+=1
 q[e]=v;return bytes(q)
def V(b):
 a=0;t=0
 for i,p in enumerate(b):
  if p==1:a+=100;t+=VM[i]
  elif p==2:a+=K;t+=VK[i]
  elif p==3:a-=100;t-=VM[MR[i]]
  elif p==4:a-=K;t-=VK[MR[i]]
 return a+t+int(a*(b.count(0)-8)/96)
W=10**6;MATE=100000
def Z(b,m):
 p,f=m;v=0
 for c in f:v+=K if b[c] in(2,4) else 100
 if R(b[p[0]],p[-1]):v+=30
 return v
def Q(b,s,a,e,q,l):
 NN[0]+=1
 if NN[0]>NL:raise O
 if q>=40:return 0
 ms=G(b,s)
 if not ms:return -MATE+l
 if GP[0]+l>=400:return 0
 t=s*V(b)
 if t>=e:return e
 if t>a:a=t
 c=[m for m in ms if m[1]]
 if not c:return t
 c.sort(key=lambda m:Z(b,m),reverse=True)
 for m in c:
  v=-Q(Y(b,m),-s,-e,-a,0,l+1)
  if v>a:a=v
  if a>=e:return e
 return a
def S(b,s,d,a,e,q,l):
 NN[0]+=1
 if NN[0]>NL:raise O
 if q>=40:return 0
 if d<=0:return Q(b,s,a,e,q,l)
 n=400-GP[0]-l;k=(b,s,q,n if n<=128 else 0);x=T.get(k)
 if x and x[0]>=d and(x[2]==0 or(x[2]==1 and x[1]>=e)or(x[2]==2 and x[1]<=a)):return x[1]
 ms=G(b,s)
 if not ms:return -MATE+l
 if n<=0:return 0
 t=x[3] if x else None
 def o(m):
  p,f=m
  if m==t:return(3,0,0)
  if f:return(2,Z(b,m),0)
  if m==KL.get(l):return(1,1000,0)
  if R(b[p[0]],p[-1]):return(1,500,0)
  return(0,0,0)
 ms.sort(key=lambda m:o(m),reverse=True)
 y=-W;bm=None;fl=2
 for m in ms:
  v=-S(Y(b,m),-s,d-1,-e,-a,0 if m[1] else q+1,l+1)
  if v>y:y=v;bm=m
  if v>a:a=v;fl=0
  if a>=e:
   fl=1
   if not m[1] and not R(b[m[0][0]],m[0][-1]):KL[l]=m
   break
 T[k]=(d,y,fl,bm);return y
def P(z):
 w=z.split();return bytes('.bBwW'.index(c) for c in w[0]),1 if w[1]=='b' else-1,int(w[2])
SI={NM[i]:i for i in range(32)}
def C(z,L,l=0):
 b,s,q=P(z);GP[0]=l;R=[]
 for v in L:
  p=tuple(SI[v[i:i+2]] for i in range(0,len(v),2))
  f=[next(J[a][d][0] for d in range(4) if J[a][d][1]==c) for a,c in zip(p,p[1:]) if abs(a//4-c//4)==2]
  R.append((v,(p,tuple(f))))
 if len(R)==1:return L[0]
 NN[0]=0
 if len(T)>200000:T.clear()
 w=R[0];R.sort(key=lambda c:Z(b,c[1]),reverse=True)
 for d in range(1,13):
  try:
   h={};a=-W
   for v,m in R:
    u=-S(Y(b,m),-s,d-1,-W,-a,0 if m[1] else q+1,1);h[v]=u
    if u>a:a=u
   R.sort(key=lambda c:h[c[0]],reverse=True);w=R[0]
  except O:break
 return w[0]
def A(p,y):
 r=urllib.request.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r) as z:return json.load(z)
while True:
 g=A("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=A("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"],g.get("plies",0))})
