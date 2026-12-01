import json,os,http.client as h
U=os.environ['MAKEFUN_ENV_URL']
a=U[7:].split(':')
def nc():return h.HTTPConnection(a[0],int(a[1]))
C=nc()
def post(p,b):
 global C
 try:
  C.request('POST',p,json.dumps(b));r=C.getresponse()
  if r.status<400:return json.load(r)
 except:0
 C=nc();C.request('POST',p,json.dumps(b));r=C.getresponse()
 return json.load(r)
M=[0]*32;K=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);m=[0,0,2,4,7,11,16,0][r]+3*(1<r<6 and 1<f<6)-(f in(0,7))
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 M[q]=m;K[q]=3*(min(f,7-f)+min(r,7-r)-2)
CR=(0xF0000000,15);MT=100000
TT={}
N=0;AB=False
EV=252645135;OD=EV<<4;F0=16843009;F7=F0<<7;F1=286331153;F6=F1<<3;M32=4294967295
CB=((EV,F1,3,4),(OD,F1,4,3),(EV,F6,4,5),(OD,F6,5,4))
CW=((EV,F1,-5,-4),(OD,F1,-4,-5),(EV,F6,-4,-3),(OD,F6,-3,-4))
SB=((EV,F0,3,0),(OD,0,4,0),(EV,0,4,0),(OD,F7,5,0))
SW=((EV,F0,-5,0),(OD,0,-4,0),(EV,0,-4,0),(OD,F7,-3,0))
def sh(m,d):return m<<d if d>0 else m>>-d
def gen(b,w,g,sd):
 us,th=(b,w) if sd==0 else(w,b);oc=b|w;out=[]
 def jp(st,q,kg,oc,th,tk):
  f=0 if kg else 2*sd;l=3 if kg else f+1;an=False
  r=q>>2;fl=(q&3)*2+(r&1)
  for d in range(f,l+1):
   a=1 if d<2 else-1;e=1 if d%2 else-1
   r2=r+2*a;f2=fl+2*e;ld=r2*4+(f2>>1) if (r2|f2)&~7==0 else-1
   if ld<0 or oc>>ld&1:continue
   md2=(r+a)*4+((fl+e)>>1)
   if not th>>md2&1:continue
   an=True;t=tk|1<<md2
   if not kg and CR[sd]>>ld&1:out.append(st|ld<<5|t<<10)
   else:jp(st,ld,kg,oc&~(1<<md2),th&~(1<<md2),t)
  if not an and tk:out.append(st|q<<5|tk<<10)
 def en(pc,kg,cs,cp):
  for par,ex,s1,s2 in cs:
   if cp:
    mid=sh(pc&par&~ex,s1)&th
    if not mid:continue
    land=sh(mid,s2)&~oc&M32
    while land:
     l=(land&-land).bit_length()-1;land&=land-1
     f=l-s2-s1;m=l-s2;tk=1<<m
     if not kg and CR[sd]>>l&1:out.append(f|l<<5|tk<<10)
     else:jp(f,l,kg,oc&~(1<<f)&~(1<<m),th&~(1<<m),tk)
   else:
    t=sh(pc&par&~ex,s1)&~oc&M32
    while t:
     q=(t&-t).bit_length()-1;t&=t-1
     out.append(q-s1|q<<5)
 men=us&~g;kgm=us&g
 en(men,0,CB if sd==0 else CW,1)
 if kgm:en(kgm,1,CB+CW,1)
 if out:return out
 en(men,0,SB if sd==0 else SW,0)
 if kgm:en(kgm,0,SB+SW,0)
 return out
def ap(b,w,g,sd,mv):
 f=mv&31;t=mv>>5&31;c=mv>>10
 if sd==0:nb=b^1<<f^1<<t;nw=w&~c
 else:nw=w^1<<f^1<<t;nb=b&~c
 ng=g&~c&~(1<<f)|(1<<t if g>>f&1 or CR[sd]>>t&1 else 0)
 return nb,nw,ng
def ev(b,w,g,sd):
 mt=ps=0
 for m,sg in((b,1),(w,-1)):
  while m:
   q=(m&-m).bit_length()-1;m&=m-1;t=q if sg>0 else 31-q
   if g>>q&1:mt+=175*sg;ps+=K[t]*sg
   else:mt+=100*sg;ps+=M[t]*sg
 return mt+ps if sd==0 else-mt-ps
def sr(b,w,g,sd,d,al,be):
 global N,AB
 N+=1
 if N>=10000:AB=True;return 0
 mv=gen(b,w,g,sd)
 if not mv:return -MT
 if d<=0 and not mv[0]>>10:return ev(b,w,g,sd)
 key=(b,w,g,sd);e=TT.get(key);tm=e[3] if e else-1
 if e and e[0]>=d and(e[1]>=be if e[2]==2 else e[1]<=al if e[2]==3 else 1):return e[1]
 def kk(x):
  c=x>>10
  if x==tm:return 9e6
  if c:return 5e5+1000*(c.bit_count()+2*(c&g).bit_count())
  return 0
 mv.sort(key=kk,reverse=True)
 a0=al;bs=-MT-1;bm=mv[0]
 for x in mv:
  nb,nw,ng=ap(b,w,g,sd,x)
  s=-sr(nb,nw,ng,1-sd,d-1,-be,-al)
  if AB:return 0
  if s>bs:bs=s;bm=x
  if s>al:al=s
  if al>=be:break
 TT[key]=(d,bs,2 if bs>=be else 1 if bs>a0 else 3,bm)
 return bs
def ch(g):
 s=g['position'];b=w=gg=0
 for i,c in enumerate(s[:32]):
  if c!='.':
   m=1<<i
   if c in'bB':b|=m
   else:w|=m
   if c.isupper():gg|=m
 sd=s[33]=='w';lg=g['legal_moves']
 if len(lg)==1:return lg[0]
 rm=[]
 for t in lg:
  s=[(int(t[i+1])-1)*4+((ord(t[i])-97)>>1) for i in range(0,len(t),2)];c=0
  for a,z in zip(s,s[1:]):
   if abs(a-z)in(7,9):c|=1<<((a+z)//2+((a>>2&1)&((a&3)+(z&3))&1))
  rm.append((s[0]|s[-1]<<5|c<<10,t))
 global N,AB
 best=(0,)+rm[0];od=rm
 for d in range(12):
  N=0;AB=False;al=-MT-1;ns=[]
  for mv,tx in od:
   nb,nw,ng=ap(b,w,gg,sd,mv)
   s=-sr(nb,nw,ng,1-sd,d,-MT-1,-al)
   if AB:break
   ns.append((-s,mv,tx))
   if s>al:al=s
  if AB:break
  ns.sort();best=ns[0]
 return best[2]
while True:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':g=post('/move',{'game':g['game'],'move':ch(g)})
