import json,os,sys,random,urllib.request,urllib.error
KV=170;RSG=-650
F="abcdefgh";ST=[[0]*4 for _ in range(32)];JU=[[0]*4 for _ in range(32)]
for q in range(32):
 r,f=q>>2,((q&3)<<1)|(q>>2&1)
 for d,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x,y=r+a,f+b;ST[q][d]=x*4+(y>>1) if 0<=x<8 and 0<=y<8 else -1
  x,y=r+2*a,f+2*b;JU[q][d]=(ST[q][d],x*4+(y>>1)) if 0<=x<8 and 0<=y<8 else -1
NM=[F[((q&3)<<1)|(q>>2&1)]+str((q>>2)+1) for q in range(32)]
def SL(T,ds):return[tuple(T[q][d]for d in ds if T[q][d]!=-1)for q in range(32)]
SB,SW,SK=SL(ST,(0,1)),SL(ST,(2,3)),SL(ST,(0,1,2,3))
JB,JW,JK=SL(JU,(0,1)),SL(JU,(2,3)),SL(JU,(0,1,2,3))
R=random.Random(20261204);ZB=[[R.getrandbits(64)for _ in range(32)]for _ in range(4)];ZS=R.getrandbits(64)
AD=(0,3,5,8,12,17,24,0)
MP=[AD[q>>2]+6-abs(2*(((q&3)<<1)|(q>>2&1))-7)//2+(11 if q==0 else 5 if q<4 else 0)for q in range(32)]
KP=[2*(6-abs(2*(((q&3)<<1)|(q>>2&1))-7)//2)+3-abs(2*(q>>2)-7)//2 for q in range(32)]
MW=[MP[31-q]for q in range(32)];KW=[KP[31-q]for q in range(32)]
def TB(p):return[[sum(p[c*8+i]for i in range(8)if b>>i&1)for b in range(256)]for c in range(4)]
T1,T2,T3,T4=TB(MP),TB(MW),TB(KP),TB(KW)
BA=sum(1<<s for s in range(12,28));WA=sum(1<<s for s in range(4,20))
def DF(cu,ik,mn,kg,em,ek,pa,cv,jt,fr,cp):
 oc=mn|kg|em|ek;en=em|ek;fd=0
 for md,ld in jt[cu]:
  mb=1<<md
  if en&mb and not oc>>ld&1:
   fd=1;v=KV if ek&mb else 100;e2,k2=em&~mb,ek&~mb
   if ik:m2,g2=mn,(kg&~(1<<cu))|(1<<ld)
   else:m2,g2=(mn&~(1<<cu))|(1<<ld),kg
   if not ik and ld>>2==fr:cp.append((pa+(ld,),m2&~(1<<ld),g2|(1<<ld),e2,k2,cv+v,1))
   else:DF(ld,ik,m2,g2,e2,k2,pa+(ld,),cv+v,jt,fr,cp)
 if not fd and len(pa)>1:cp.append((pa,mn,kg,em,ek,cv,0))
def GM(bm,bk,wm,wk,sd):
 if sd==0:mn,kg,em,ek,st,jt,fr=bm,bk,wm,wk,SB,JB,7
 else:mn,kg,em,ek,st,jt,fr=wm,wk,bm,bk,SW,JW,0
 oc=bm|bk|wm|wk;en=em|ek;cp=[]
 for bb,ik,jj in((mn,0,jt),(kg,1,JK)):
  b=bb
  while b:
   l=b&-b;q=l.bit_length()-1;b^=l
   for md,ld in jj[q]:
    if en>>md&1 and not oc>>ld&1:DF(q,ik,mn,kg,em,ek,(q,),0,jj,fr,cp);break
 if cp:mv=cp
 else:
  mv=[]
  b=mn
  while b:
   l=b&-b;q=l.bit_length()-1;b^=l;mq=mn&~(1<<q)
   for t in st[q]:
    if not oc>>t&1:
     if t>>2==fr:mv.append(((q,t),mq,kg|(1<<t),em,ek,0,1))
     else:mv.append(((q,t),mq|(1<<t),kg,em,ek,0,0))
  b=kg
  while b:
   l=b&-b;q=l.bit_length()-1;b^=l;mq=kg&~(1<<q)
   for t in SK[q]:
    if not oc>>t&1:mv.append(((q,t),mn,mq|(1<<t),em,ek,0,0))
 return mv if sd==0 else[(p,e,k,m,g,c,r)for p,m,g,e,k,c,r in mv]
def EVB(bm,bk,wm,wk):
 s=100*(bm.bit_count()-wm.bit_count())+KV*(bk.bit_count()-wk.bit_count())
 for c in range(4):s+=T1[c][bm>>8*c&255]-T2[c][wm>>8*c&255]+T3[c][bk>>8*c&255]-T4[c][wk>>8*c&255]
 return s
def EVD(bm,bk,wm,wk):
 nb,nw,kb,kw=bm.bit_count(),wm.bit_count(),bk.bit_count(),wk.bit_count()
 mt=100*(nb-nw)+KV*(kb-kw);s=0
 for bb,zz,ee,sg in((bm,BA,wm,1),(wm,WA,bm,-1)):
  b=bb&zz
  while b:
   l=b&-b;q=l.bit_length()-1;b^=l;r=q>>2
   if sg>0:
    if not ee>>(r+1)*4:s+=(r-2)*4
   elif not ee&((1<<r*4)-1):s-=(5-r)*4
 s+=mt*(24-(nb+nw+kb+kw))//48
 if nb+nw+kb+kw<=8:
  for c in range(4):s+=T3[c][bk>>8*c&255]-T4[c][wk>>8*c&255]
  oc=bm|bk|wm|wk
  for kg_,em_,sg in ((bk,wm,1),(wk,bm,-1)):
   b=kg_
   while b:
    l=b&-b;q=l.bit_length()-1;b^=l
    mob=sum(1 for t in SK[q]if not oc>>t&1);s+=sg*mob*3
    if em_:
     r0,f0=q>>2,((q&3)<<1)|(q>>2&1);dm=99;b2=em_
     while b2:
      l2=b2&-b2;q2=l2.bit_length()-1;b2^=l2
      dm=min(dm,abs(r0-(q2>>2))+abs(f0-(((q2&3)<<1)|(q2>>2&1))))
     s+=sg*max(0,12-dm)
 return s
MA=100000;TT={};HS=[0]*1024;KL=[[None,None]for _ in range(64)];ND=0;BG=999999;LS=0
def ZK(bm,bk,wm,wk,sd):
 k=ZS if sd else 0
 for t,bb in enumerate((bm,bk,wm,wk)):
  b=bb
  while b:l=b&-b;k^=ZB[t][l.bit_length()-1];b^=l
 return k
def CK(k,m,bm,bk,wm,wk,sd):
 p=m[0];k^=ZS
 if sd==0:mt,kt,et,ft,mn,kg,em,ek,mp,kp,ep,fp,sg=0,1,2,3,bm,bk,wm,wk,MP,KP,MW,KW,1
 else:mt,kt,et,ft,mn,kg,em,ek,mp,kp,ep,fp,sg=2,3,0,1,wm,wk,bm,bk,MW,KW,MP,KP,-1
 ik=kg>>p[0]&1;k^=ZB[kt if ik else mt][p[0]];k^=ZB[kt if ik or m[6]else mt][p[-1]]
 dv=sg*((kp[p[-1]]-kp[p[0]])if ik else(KV-100+kp[p[-1]]-mp[p[0]])if m[6]else(mp[p[-1]]-mp[p[0]]))
 for i in range(len(p)-1):
  a,b_=p[i],p[i+1]
  if abs((b_>>2)-(a>>2))==2:
   md=((a>>2)+(b_>>2))//2*4+((((a&3)<<1|(a>>2&1))+((b_&3)<<1|(b_>>2&1)))//4);ekd=ek>>md&1;k^=ZB[ft if ekd else et][md];dv+=sg*((KV+fp[md])if ekd else(100+ep[md]))
 return k,dv
def SR(bm,bk,wm,wk,sd,dp,al,be,pl,nc,k,cn,ev):
 global ND;ND+=1
 if ND>BG:return al
 if nc>=40:return 0
 e=TT.get(k);tm=None
 if e is not None:
  ed,ef,es,tm=e
  if ed>=dp and pl>0:
   if ef==0:return es
   if ef==1 and es>=be:return es
   if ef==2 and es<=al:return es
 mv=GM(bm,bk,wm,wk,sd)
 if not mv:return -MA+pl
 ic=mv[0][5]>0
 evs=ev if sd==0 else-ev
 if dp<=0 and not ic:return evs+(EVD(bm,bk,wm,wk)if sd==0 else-EVD(bm,bk,wm,wk))
 if cn and dp>=3 and not ic and pl>0 and(bm if sd==0 else wm):
  sc=-SR(bm,bk,wm,wk,sd^1,dp-3,-be,-be+1,pl+1,nc+1,k^ZS,0,ev)
  if sc>=be:return sc
 fu=evs+(300 if dp==1 else 450)if dp<=2 and not ic else 999999
 k0,k1=KL[pl&63]
 mv.sort(key=(lambda m:-m[5])if ic else(lambda m:(m[0]!=tm,m[0]!=k0,m[0]!=k1,-m[5],-m[6],-HS[m[0][0]*32+m[0][-1]])))
 bs=-MA-1;bv=mv[0][0];fl=2;a=al
 for i,m in enumerate(mv):
  if i>0 and m[5]==0 and fu<=a:continue
  if dp<=0 and i>0 and evs+m[5]+280<=a:continue
  n2=0 if m[5]>0 else nc+1;ck,dv=CK(k,m,bm,bk,wm,wk,sd)
  rd=1 if i>=3 and dp>=3 and m[5]==0 and not ic else 0
  ex=1 if ic and pl<48 else 0
  if i==0:sc=-SR(m[1],m[2],m[3],m[4],sd^1,dp-1+ex,-be,-a,pl+1,n2,ck,1,ev+dv)
  else:
   sc=-SR(m[1],m[2],m[3],m[4],sd^1,dp-1-rd+ex,-a-1,-a,pl+1,n2,ck,1,ev+dv)
   if sc>a and(rd or sc<be):sc=-SR(m[1],m[2],m[3],m[4],sd^1,dp-1+ex,-be,-a,pl+1,n2,ck,1,ev+dv)
  if sc>bs:bs,bv=sc,m[0]
  if sc>a:
   a,fl=sc,0
   if a>=be:
    fl=1
    if m[5]==0:
     HS[m[0][0]*32+m[0][-1]]+=dp*dp
     if KL[pl&63][0]!=m[0]:KL[pl&63][1]=KL[pl&63][0];KL[pl&63][0]=m[0]
    break
 if ND<=BG and len(TT)<600000:TT[k]=(dp,fl,bs,bv)
 return bs
def CH(bm,bk,wm,wk,sd,nc,hc):
 global ND
 mv=GM(bm,bk,wm,wk,sd)
 if len(mv)==1:return mv[0][0],0
 global BG,LS
 pc=(bm|bk|wm|wk).bit_count();bg=BG=10500 if pc<=8 else 6000 if pc<=10 else 3800 if pc<=17 else 2300
 if pc>=20:LS=0
 if LS<-200 or(LS>300 and pc>10):bg=BG=bg//2
 k=ZK(bm,bk,wm,wk,sd);e0=EVB(bm,bk,wm,wk);bp,bs=mv[0][0],-MA-1;dp=1
 while dp<=30:
  ND=0;lo,hi=(-MA-1,MA+1)if dp<5 else(bs-40,bs+40)
  while True:
   a=lo;cp,cs=bp,-MA-1;ab=0
   mv.sort(key=lambda m:(m[0]!=bp,-m[5],-m[6]))
   for m in mv:
    n2=0 if m[5]>0 else nc+1;ck,dv=CK(k,m,bm,bk,wm,wk,sd)
    sc=-SR(m[1],m[2],m[3],m[4],sd^1,dp-1,-hi,-a,1,n2,ck,1,e0+dv)
    if ND>bg:ab=1;break
    if sc>=hi:sc=-SR(m[1],m[2],m[3],m[4],sd^1,dp-1,-MA-1,-a,1,n2,ck,1,e0+dv)
    if ND>bg:ab=1;break
    sn=hc.get(m[1]|m[2]<<32|m[3]<<64|m[4]<<96,0)
    if sc>60 and sn>=1:sc-=(100 if pc<=10 else 60)*sn
    if sc<-100 and m[5]==0:sc+=min(n2,40)
    if sc>100 and m[5]>0:sc+=min(nc,30)*(2 if pc<=10 else 1)
    if sc>cs:cs,cp=sc,m[0]
    if sc>a:a=sc
   if ab or cs>lo or lo==-MA-1:break
   lo=-MA-1
   if ND>bg:ab=1;break
   sn=hc.get(m[1]|m[2]<<32|m[3]<<64|m[4]<<96,0)
   if sc>60 and sn>=1:sc-=(100 if pc<=10 else 60)*sn
   if sc<-100 and m[5]==0:sc+=min(n2,40)
   if sc>100 and m[5]>0:sc+=min(nc,30)*(2 if pc<=10 else 1)
   if sc>cs:cs,cp=sc,m[0]
   if sc>a:a=sc
  if ab and dp>1:break
  bp,bs=cp,cs;LS=bs
  if ND>bg or bs>MA-1000:break
  if dp>=5 and(bs>200 or bs<-200):break
  dp+=1
 return bp,bs
def PP(po):
 z=po.split()
 return(sum(1<<i for i,c in enumerate(z[0])if c==x)for x in'bBwW'),0 if z[1]=='b'else 1,int(z[2])if len(z)>2 else 0
EU=os.environ.get("MAKEFUN_ENV_URL")
def PO(pa,bd):
 rq=urllib.request.Request(EU+pa,data=json.dumps(bd).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(rq)as rs:return json.load(rs)
 except urllib.error.HTTPError as e:sys.exit(f"{pa}: HTTP {e.code} {e.read().decode(errors='replace')}")
def main():
 if not EU:sys.exit("MAKEFUN_ENV_URL is not set")
 while True:
  g=PO("/game",{})
  if g["status"]=="done":break
  hc={}
  while g["status"]=="your_move":
   (bm,bk,wm,wk),sd,nc=PP(g["position"]);lg=g["legal_moves"]
   kk=bm|bk<<32|wm<<64|wk<<96;hc[kk]=hc.get(kk,0)+1
   if len(lg)==1:mv=lg[0]
   else:
    pa,sc=CH(bm,bk,wm,wk,sd,nc,hc)
    if sc<=RSG and g["plies"]>16:g=PO("/resign",{"game":g["game"]});break
    for m in GM(bm,bk,wm,wk,sd):
     if m[0]==pa:kk=m[1]|m[2]<<32|m[3]<<64|m[4]<<96;hc[kk]=hc.get(kk,0)+1
    mv="".join(NM[s]for s in pa)
    if mv not in lg:mv=lg[0]
   g=PO("/move",{"game":g["game"],"move":mv})
  print(g['game'],g.get('outcome'),g.get('reason'),file=sys.stderr)
 print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
if __name__=="__main__":main()
