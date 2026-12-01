import os,json,http.client as c
U=os.environ['MAKEFUN_ENV_URL']
a=U.split('/')[2].split(':');H=a[0];P=int(a[1])if len(a)>1 else 80
C=[0]
def post(q,d):
 for _ in(0,1):
  try:
   if not C[0]:C[0]=c.HTTPConnection(H,P,timeout=9)
   C[0].request('POST',q,json.dumps(d))
   r=C[0].getresponse();return r.status,json.loads(r.read())
  except Exception:C[0]=0
 return 0,{}
R=[i//4 for i in range(32)];F=[(i%4)*2+(R[i]&1)for i in range(32)];X=[chr(97+F[i])+str(R[i]+1)for i in range(32)]
def Q(f,r):return r*4+f//2 if -1<f<8 and -1<r<8 and(f+r)%2==0 else -1
J=[[]for _ in range(32)];S=[[]for _ in J]
for i in range(32):
 f=F[i];r=R[i]
 for d,e in((1,1),(1,-1),(-1,1),(-1,-1)):
  m=Q(f+d,r+e);l=Q(f+2*d,r+2*e)
  if m>=0:S[i].append((m,e))
  if m>=0 and l>=0:J[i].append((m,l,e))
def G(b,s,i,p,t,v,o):
 f=0
 for m,l,e in J[i]:
  if abs(p)!=2 and e!=s:continue
  if b[l]==0 and b[m]*s<0:
   f=1;z=b[m];b[m]=0;b[i]=0;b[l]=p
   if abs(p)==1 and R[l]==(7 if s>0 else 0):o.append((t+(l,),v+(m,)))
   else:G(b,s,l,p,t+(l,),v+(m,),o)
   b[l]=0;b[m]=z;b[i]=p
 if not f and v:o.append((t,v))
def M(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and p*s>0:G(b,s,i,p,(i,),(),o)
 if o:return o
 for i,p in enumerate(b):
  if p and p*s>0:
   for d,e in S[i]:
    if b[d]==0 and(abs(p)==2 or e==s):o.append(((i,d),()))
 return o
def A(b,m):
 t,v=m;p=b[t[0]];b[t[0]]=0
 for x in v:b[x]=0
 l=t[-1];b[l]=p*2 if abs(p)==1 and R[l]==(7 if p>0 else 0)else p
def Z(b,m,p,v):
 t,w=m;b[t[-1]]=0
 for x,y in zip(w,v):b[x]=y
 b[t[0]]=p
def E(b):
 m=0;q=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=R[i];f=F[i];c=min(f,7-f)+min(r,7-r);w=(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)
   if p==1:m+=100;q+=L[r]+w+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 0)
   elif p==2:m+=175;q+=3*c-6
   elif p==-1:m-=100;q-=L[7-r]+w+(8 if r==7 and f in(2,6)else 4 if r==7 and f==4 else 0)
   else:m-=175;q-=3*c-6
 return m+q+m*(24-n)//96
B=[0];T=[0];D={};L=[0,0,2,4,7,11,16,0]
def V(b,s,a,y,q):
 B[0]+=1
 if B[0]>30000:T[0]=1;return 0
 t=E(b)*s
 if t>=y:return y
 if t>a:a=t
 m=[x for x in M(b,s) if x[1]]
 if not m:return a
 m.sort(key=lambda x:-sum(100+160*(abs(b[z])>1)for z in x[1]))
 for x in m:
  p=b[x[0][0]];v=[b[z] for z in x[1]];A(b,x);r=-V(b,-s,-y,-a,q+1);Z(b,x,p,v)
  if T[0]:return 0
  if r>=y:return y
  if r>a:a=r
 return a
def W(b,s,d,a,y,q):
 B[0]+=1
 if B[0]>30000:T[0]=1;return 0
 if d<=0:return V(b,s,a,y,q)
 k=(bytes([x+2 for x in b]),s);e=D.get(k)
 if e and e[0]>=d and(e[1]==0 or(e[1]==1 and e[2]<=a)or(e[1]==2 and e[2]>=y)):return e[2]
 m=M(b,s)
 if not m:return -100000+q
 m.sort(key=lambda x:-((100000 if e and x==e[3] else 0)+sum(100+160*(abs(b[z])>1)for z in x[1])*10))
 g=-10**9;h=m[0];w=a
 for x in m:
  p=b[x[0][0]];v=[b[z] for z in x[1]];A(b,x);r=-W(b,-s,d-1,-y,-w,q+1);Z(b,x,p,v)
  if T[0]:return 0
  if r>g:g=r;h=x
  if r>w:w=r
  if w>=y:break
 D[k]=(d,(g<=a)+2*(g>=y),g,h)
 return g
def Y(pos,lm):
 b=[{'.':0,'b':1,'B':2,'w':-1,'W':-2}[z]for z in pos[:32]];s=1 if pos[33]=='b' else -1
 if len(lm)==1:return lm[0]
 ms=[]
 for z in lm:
  q=[(int(z[j+1])-1)*4+(ord(z[j])-97)//2 for j in range(0,len(z),2)]
  v=[]if len(q)==2 and abs(R[q[1]]-R[q[0]])==1 else[next(m for m,l,e in J[q[j]]if l==q[j+1])for j in range(len(q)-1)]
  ms.append((tuple(q),tuple(v)))
 if not ms:ms=M(b,s)
 D.clear();B[0]=T[0]=0
 best=ms[0];d=1
 while d<=14 and not T[0]:
  cur=None;a=-10**9
  ms.sort(key=lambda x:x!=best)
  for x in ms:
   p=b[x[0][0]];v=[b[z] for z in x[1]];A(b,x);r=-W(b,-s,d-1,-10**9,-a,1);Z(b,x,p,v)
   if T[0]:break
   if r>a:a=r;cur=x
  if not T[0] and cur is not None:best=cur
  d+=1
 return ''.join(X[i]for i in best[0])
while 1:
 _,g=post('/game',{})
 if not g or g.get('status')=='done':break
 n=g['game'];o=set()
 while g.get('status')=='your_move':
  lm=[z for z in g.get('legal_moves') or [] if z not in o]
  if not lm:post('/resign',{'game':n});break
  mv=Y(g['position'],lm)
  s2,g2=post('/move',{'game':n,'move':mv})
  if s2>=400 or 'status' not in g2:
   o.add(mv);_,g=post('/game',{});continue
  g=g2
