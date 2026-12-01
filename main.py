import json,os,sys
from urllib.request import Request,urlopen
U=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
SN=[F[(i%4)*2+(i//4&1)]+str(i//4+1) for i in range(32)]
NB=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);d=[]
 for a,b in((1,1),(-1,1),(1,-1),(-1,-1)):
  x,y=f+a,r+b
  if 0<=x<8 and 0<=y<8:
   j=y*4+(x-(y&1))//2;c,e=f+2*a,r+2*b;k=e*4+(c-(e&1))//2 if 0<=c<8 and 0<=e<8 else -1;d.append((j,k,b))
 NB.append(tuple(d))
TT={};N=0;LIM=6000
class B(Exception):pass
def ev(bm,bk,wm,wk):
 s=n=m=0
 for q,sg,kg in((bm,1,0),(bk,1,1),(wm,-1,0),(wk,-1,1)):
  while q:
   x=q&-q;q^=x;i=x.bit_length()-1;r=i//4;f=(i%4)*2+(r&1)
   if kg:v=175+(2 if 2<=f<=5 and 2<=r<=5 else 0)
   else:
    t=r if sg>0 else 7-r;v=100+3*t+(2 if f in(3,4) else 1 if f in(2,5) else 0)+(4 if t==0 else 0)
   s+=sg*v;n+=1;m+=sg*(175 if kg else 100)
 if n<12:s+=m*(12-n)//12
 return s
def gen(bm,bk,wm,wk,sd):
 if sd:om,ok,em,ek=wm,wk,bm,bk
 else:om,ok,em,ek=bm,bk,wm,wk
 oc=bm|bk|wm|wk;rs=[]
 def ap(pa,a,b,c,d,cp):rs.append((pa,)+((a,b,c,d) if sd==0 else (c,d,a,b))+(cp,))
 def jp(s,om,ok,em,ek,pa,cp):
  ex=0;mn=(om>>s)&1;fw=1 if sd==0 else -1
  for j,k,dr in NB[s]:
   if k>=0 and (em|ek)>>j&1 and not (om|ok|em|ek)>>k&1 and (not mn or dr==fw):
    ex=1;a,b,c,d=om,ok,em,ek
    if mn:a&=~(1<<s)
    else:b&=~(1<<s)
    if em>>j&1:c&=~(1<<j)
    else:d&=~(1<<j)
    cr=(sd==0 and k>27) or (sd==1 and k<4)
    if mn and not cr:a|=1<<k
    else:b|=1<<k
    if cr:ap(pa+[k],a,b,c,d,cp+1)
    else:jp(k,a,b,c,d,pa+[k],cp+1)
  if not ex and cp:ap(pa,om,ok,em,ek,cp)
 b=om|ok
 while b:
  x=b&-b;b^=x;jp(x.bit_length()-1,om,ok,em,ek,[x.bit_length()-1],0)
 if rs:
  rs.sort(key=lambda z:(-z[5],-(z[0][-1]>27 if sd==0 else z[0][-1]<4)))
  return rs
 for bb,man in((om,1),(ok,0)):
  b=bb
  while b:
   x=b&-b;b^=x;s=x.bit_length()-1
   for j,k,dr in NB[s]:
    if (not man or dr==(1 if sd==0 else -1)) and not (oc>>j)&1:
     a,b2=om,ok
     if man:a&=~(1<<s)
     else:b2&=~(1<<s)
     cr=(sd==0 and j>27) or (sd==1 and j<4)
     if man and not cr:a|=1<<j
     else:b2|=1<<j
     ap([s,j],a,b2,em,ek,0)
 rs.sort(key=lambda z:-(z[0][-1]>27 if sd==0 else z[0][-1]<4))
 return rs
def sr(bm,bk,wm,wk,sd,d,al,be,pl,nc):
 global N
 N+=1
 if N>LIM:raise B
 if nc>=40:return 0
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return -9990+pl
 if d<=0 and not ms[0][5]:
  v=ev(bm,bk,wm,wk);return v if sd==0 else -v
 ky=0
 if d>0:
  ky=bm|bk<<32|wm<<64|wk<<96|sd<<128;e=TT.get(ky)
  if e:
   if e[0]>=d and (e[2]==0 or (e[2]==1 and e[1]>=be) or (e[2]==2 and e[1]<=al)):return e[1]
   bp=e[3]
   for i,z in enumerate(ms):
    if z[0]==bp:ms.insert(0,ms.pop(i));break
 bs=-99999;bp=None;fl=2
 for z in ms:
  v=-sr(z[1],z[2],z[3],z[4],1-sd,d-1,-be,-al,pl+1,0 if z[5] else nc+1)
  if v>bs:bs=v;bp=z[0]
  if v>al:al=v;fl=0
  if al>=be:fl=1;break
 if d>0:
  if len(TT)>150000:TT.clear()
  TT[ky]=(d,bs,fl,bp)
 return bs
def ch(bm,bk,wm,wk,sd,nc):
 global N
 ms=gen(bm,bk,wm,wk,sd)
 if len(ms)==1:return ms[0][0]
 bs=ms[0][0];N=0
 e=TT.get(bm|bk<<32|wm<<64|wk<<96|sd<<128)
 if e and e[3] in [z[0] for z in ms]:ms.sort(key=lambda z:z[0]!=e[3])
 for d in range(1,17):
  try:
   v0=al=-99999;bb=bs;sc=[]
   for z in ms:
    v=-sr(z[1],z[2],z[3],z[4],1-sd,d-1,-99999,-al,1,0 if z[5] else nc+1)
    sc.append((v,z))
    if v>v0:v0=v;bb=z[0]
    if v>al:al=v
  except B:break
  bs=bb;sc.sort(key=lambda t:-t[0]);ms=[z for v,z in sc]
 return bs
def post(p,b):
 q=Request(U+p,data=json.dumps(b).encode(),headers={'Content-Type':'application/json'})
 try:
  with urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(str(e)[:200])
while 1:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  p=g['position'].split();s=p[0];sd=0 if p[1]=='b' else 1
  bm=bk=wm=wk=0
  for i,c in enumerate(s):
   if c=='b':bm|=1<<i
   elif c=='B':bk|=1<<i
   elif c=='w':wm|=1<<i
   elif c=='W':wk|=1<<i
  mv=''.join(SN[i] for i in ch(bm,bk,wm,wk,sd,int(p[2])))
  g=post('/move',{'game':g['game'],'move':mv})
 print('game',g.get('game'),g.get('outcome'),g.get('reason'),file=sys.stderr)
