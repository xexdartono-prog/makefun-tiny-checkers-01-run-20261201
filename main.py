import json,os,random,urllib.request as q
U=os.environ["MAKEFUN_ENV_URL"]
G=range(32);A=abs
R=[i//4 for i in G];F=[(i%4)*2+R[i]%2 for i in G]
NM=[chr(97+F[i])+str(R[i]+1) for i in G]
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
nb=lambda i,a,b:(R[i]+a)*4+(F[i]+b)//2 if 0<=R[i]+a<8 and 0<=F[i]+b<8 else -1
ST=[[nb(i,a,b)for a,b in D]for i in G];JP=[[nb(i,2*a,2*b)for a,b in D]for i in G]
ADV=[6,4,8,14,22,32,45];CB=[2*min(F[i],7-F[i])for i in G]
_r=random.Random(1);Z=[[_r.getrandbits(64)for _ in range(5)]for i in G]
class X(Exception):pass
DR={1:(0,1),-1:(2,3)};dr=lambda p:DR.get(p,(0,1,2,3))
def caps(i,p,pt,ou):
 f=0
 for d in dr(p):
  m=ST[i][d];l=JP[i][d]
  if l>=0 and B[m]*p<0 and B[l]==0:
   f=1;q=B[m];B[i]=B[m]=0;B[l]=p
   if A(p)==1 and (R[l]==7 if p>0 else R[l]==0):ou.append(pt+(l,))
   else:caps(l,p,pt+(l,),ou)
   B[i]=p;B[m]=q;B[l]=0
 if not f and len(pt)>1:ou.append(pt)
def gen(sd):
 out=[]
 for i in G:
  if B[i]*sd>0:caps(i,B[i],(i,),out)
 if out:return out
 return [(i,ST[i][d])for i in G if B[i]*sd>0 for d in dr(B[i])if ST[i][d]>=0 and B[ST[i][d]]==0]
def ic(m):return A(R[m[1]]-R[m[0]])==2
def md(a,b):return ((R[a]+R[b])//2)*4+((F[a]+F[b])//2)//2
def ap(m):
 global H
 p=B[m[0]];cap=[];H^=Z[m[0]][p+2];B[m[0]]=0
 for a,b in zip(m,m[1:]):
  if A(R[b]-R[a])==2:
   x=md(a,b);cap.append((x,B[x]));H^=Z[x][B[x]+2];B[x]=0
 np=p*2 if A(p)==1 and (R[m[-1]]==7 if p>0 else R[m[-1]]==0) else p
 B[m[-1]]=np;H^=Z[m[-1]][np+2];return p,cap
def un(m,u):
 global H
 p,cap=u;H^=Z[m[-1]][B[m[-1]]+2];B[m[-1]]=0;B[m[0]]=p;H^=Z[m[0]][p+2]
 for x,q in cap:B[x]=q;H^=Z[x][q+2]
def ev(sd):
 s=0;mat=0;tot=0
 for i in G:
  p=B[i]
  if not p:continue
  tot+=1;a=A(p);adv=R[i] if p>0 else 7-R[i]
  v=100+ADV[adv]+CB[i] if a==1 else 175+CB[i]//2;mb=0
  for d in dr(p):
   n=ST[i][d];l=JP[i][d];mb+=(n>=0 and B[n]==0)+2*(l>=0 and B[n]*p<0 and B[l]==0)
  sg=p//a;s+=sg*(v+3*mb);mat+=sg*(100 if a==1 else 175)
 return (s+mat*(24-tot)//24)*sd
def od(ms,ttm):
 def sc(m):
  s=HS[m[0]][m[-1]]+1000000*(m==ttm)
  for a,b in zip(m,m[1:]):
   if A(R[b]-R[a])==2:s+=10000+(300 if A(B[md(a,b)])==2 else 100)
  p=B[m[0]]
  if A(p)==1 and (R[m[-1]]==7 if p>0 else R[m[-1]]==0):s+=500
  return -s
 ms.sort(key=sc);return ms
def sr(dp,al,be,sd,nc,py):
 global N
 N+=1
 if N>BD:raise X
 if nc>=40:return 0
 ms=gen(sd)
 if not ms:return -100000+py
 cap=ic(ms[0])
 if dp<=0 and not cap:return ev(sd)
 key=(H,sd,nc);ttm=None;a0=al
 e=TT.get(key) if dp>0 else None
 if e:
  ttm=e[3]
  if e[0]>=dp:
   if e[2]==0:return e[1]
   if e[2]==1:al=max(al,e[1])
   else:be=min(be,e[1])
   if al>=be:return e[1]
 best=-10**9;bm=ms[0]
 for idx,m in enumerate(od(ms,ttm)):
  u=ap(m);nnc=0 if cap else nc+1
  if idx==0:v=-sr(dp-1,-be,-al,-sd,nnc,py+1)
  else:
   v=-sr(dp-1,-al-1,-al,-sd,nnc,py+1)
   if al<v<be:v=-sr(dp-1,-be,-al,-sd,nnc,py+1)
  un(m,u)
  if v>best:best=v;bm=m
  if v>al:al=v
  if al>=be:
   if not cap:HS[m[0]][m[-1]]+=dp*dp
   break
 if dp>0:TT[key]=(dp,best,(best<=a0)*2+(best>=be),bm)
 return best
def nm(m):return "".join(NM[x] for x in m)
def ch(ps,lg,pl=0):
 global B,H,N,TT,HS,BD
 t=ps.split();sd=1 if t[1]=="b" else -1;nc=int(t[2])
 B=[(0,1,2,-1,-2)[".bBwW".index(c)]for c in t[0]];H=0
 for i,p in enumerate(B):H^=Z[i][p+2]if p else 0
 ms=[m for m in gen(sd)if nm(m)in lg]
 if len(ms)<2:return nm(ms[0])if ms else lg[0]
 TT={};HS=[[0]*32 for _ in G];N=0
 BD=(18000 if B.count(0)>21 else 11000)//(2 if pl>110 else 1)
 best=ms[0]
 for dp in range(1,50):
  try:
   al=-10**9;cur=best;bv=-10**9
   for m in od(ms,best):
    u=ap(m);v=-sr(dp-1,-10**9,-al,-sd,0 if ic(m)else nc+1,1);un(m,u)
    if v>bv:bv=v;cur=m
    al=max(al,v)
   best=cur
  except X:break
 return nm(best)
def post(p,b):
 req=q.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(req) as r:return json.load(r)
 except Exception:return None
while 1:
 g=post("/game",{})
 if not g or g["status"]=="done":break
 while g and g["status"]=="your_move":
  L=g["legal_moves"];g=post("/move",{"game":g["game"],"move":ch(g["position"],L,g["plies"])})or post("/move",{"game":g["game"],"move":L[0]})
