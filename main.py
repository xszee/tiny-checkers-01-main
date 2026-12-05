import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
ST=[[],[],[],[],[]];JM=[[],[],[],[],[]]
D=((1,-1),(1,1),(-1,-1),(-1,1))
for i in range(32):
 r,c=i//4,i%4;f=2*c+(r&1)
 for p in (1,2,3,4):
  ds=(0,1) if p==1 else (2,3) if p==3 else (0,1,2,3)
  s=[];j=[]
  for d in ds:
   dr,df=D[d]
   f1,r1=f+df,r+dr
   if 0<=f1<8 and 0<=r1<8:s.append(r1*4+(f1-(r1&1))//2)
   f2,r2=f+2*df,r+2*dr
   if 0<=f2<8 and 0<=r2<8:j.append((r1*4+(f1-(r1&1))//2,r2*4+(f2-(r2&1))//2))
  ST[p].append(tuple(s));JM[p].append(tuple(j))
SQN=[F[(i%4)*2+((i//4)&1)]+str(i//4+1) for i in range(32)]
BM="4444222246646aa68cc8cggcgkkg0000"
BK="0220266248846aa66aa6488426620220"
MB=tuple(100+int(x,36) for x in BM);KB=tuple(300+int(x,36) for x in BK)
MW=tuple(100+int(BM[31-i],36) for i in range(32));KW=tuple(300+int(BK[31-i],36) for i in range(32))
V=((),MB,KB,MW,KW)
TT={};KIL={};HIS={}
N=0;BUD=15000;MATE=30000;BESTM=None
class AB(Exception):pass
def ev(b,t):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;s+=V[p][i] if (p-1)//2==t else -V[p][i]
 if n<=8:s+=s//5
 return s+6
def _jmp(b,i,p,t,path,cap,out):
 got=False
 for ov,la in JM[p][i]:
  q=b[ov]
  if q and (q-1)//2!=t and not b[la]:
   got=True;b[i]=0;b[ov]=0;b[la]=p
   if p%2 and la//4==(7 if p<2 else 0):out.append((path+(la,),cap+(ov,)))
   else:_jmp(b,la,p,t,path+(la,),cap+(ov,),out)
   b[i]=p;b[ov]=q;b[la]=0
 if not got and cap:out.append((path,cap))
def gen(b,t):
 caps=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==t:_jmp(b,i,p,t,(i,),(),caps)
 if caps:return caps
 st=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==t:
   for to in ST[p][i]:
    if not b[to]:st.append(((i,to),()))
 return st
def apply(b,t,m):
 path,cap=m;b2=b[:];p=b2[path[0]];b2[path[0]]=0
 for c in cap:b2[c]=0
 if p%2 and path[-1]//4==(7 if p<2 else 0):p+=1
 b2[path[-1]]=p
 return b2
def neg(b,t,d,a,be,pl,nc,pa):
 global N,BESTM
 N+=1
 if N>BUD:raise AB
 if nc>=40:return 0
 mv=gen(b,t)
 if not mv:return -MATE+pl
 if pa>=400:return 0
 cap=bool(mv[0][1])
 if d<=0 and(not cap or d<=-8):return ev(b,t)
 k=(tuple(b),t,nc);e=TT.get(k);a0=a
 if e and pl and e[0]>=d and(e[2]==0 or(e[2]==1 and e[1]>=be)or(e[2]==2 and e[1]<=a)):return e[1]
 km=KIL.get(pl)
 def key(m):
  path,cp=m;p=b[path[0]]
  s=HIS.get((p,path[-1]),0)+V[p][path[-1]]-V[p][path[0]]
  if cp:
   s+=10000+100*len(cp)
   for c in cp:s+=V[b[c]][c]
  if e and m==e[3]:s+=30000
  if km and m==km:s+=5000
  return -s
 mv.sort(key=key)
 best=-10**9;bestm=mv[0]
 for j,m in enumerate(mv):
  b2=apply(b,t,m);nc2=0 if m[1] else nc+1
  if j==0:s=-neg(b2,1-t,d-1,-be,-a,pl+1,nc2,pa+1)
  else:
   s=-neg(b2,1-t,d-1,-a-1,-a,pl+1,nc2,pa+1)
   if a<s<be:s=-neg(b2,1-t,d-1,-be,-a,pl+1,nc2,pa+1)
  if s>best:
   best=s;bestm=m
   if pl==0:BESTM=m
   if s>a:
    a=s
    if a>=be:
     if not m[1]:
      KIL[pl]=m
      pp=b[m[0][0]];HIS[(pp,m[0][-1])]=HIS.get((pp,m[0][-1]),0)+d*d
     break
 if len(TT)>300000:TT.clear()
 if abs(best)<=29000:TT[k]=(d,best,1 if best>=be else (0 if best>a0 else 2),bestm)
 return best
def post(p,d):
 r=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x)
 except urllib.error.HTTPError as e:return {"status":"err","code":e.code}
def name(m):return "".join(SQN[i] for i in m[0])
MP={".":0,"b":1,"B":2,"w":3,"W":4}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  pos=g["position"];b=[MP[c] for c in pos.split()[0]];t=0 if pos.split()[1]=="b" else 1
  nc=int(pos.split()[2]);pa=g["plies"];mv=gen(b,t);LM=g["legal_moves"];GI=g["game"]
  if len(mv)==1:m,sc=mv[0],0
  else:
   N=0;m=mv[0];sc=0
   for d in range(1,13):
    try:
     sc=neg(b,t,d,-10**9,10**9,0,nc,pa);m=BESTM
    except AB:break
    if sc<=-MATE+100:break
  g=post("/resign",{"game":g["game"]}) if sc<=-MATE+100 else post("/move",{"game":g["game"],"move":name(m)})
  if g.get("status")=="err":
   for lm in LM:
    g=post("/move",{"game":GI,"move":lm})
    if g.get("status")!="err":break
