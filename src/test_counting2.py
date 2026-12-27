# Second test of Section 5 (floating point; not part of the proof), written by the referee from PROOF.md alone.
# Starts from a RANDOM triangulation that contains H and L, flips edges while that shortens them, and tests Lemmas 2, 5, 6, 8, 9,
# inequality (4), Claims A and B and the final bounds, also on sets with collinear points.
# Usage: test_counting2.py SEED SECONDS [R]   (R: short means shorter than R; default sqrt 3). Exit status 1 if a violation is found.
import math,random,sys,time,json,itertools,os
from collections import Counter
rng=random.Random(int(sys.argv[1])); T=float(sys.argv[2]); R=float(sys.argv[3]) if len(sys.argv)>3 else 3**.5-1e-9; st=Counter(); minsl=99
def d(p,q): return math.hypot(p[0]-q[0],p[1]-q[1])
def o(a,b,c):
    v=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); return 0 if abs(v)<1e-9 else v
def ang(p,q,r):
    u=(q[0]-p[0],q[1]-p[1]);v=(r[0]-p[0],r[1]-p[1]); return math.degrees(math.atan2(abs(u[0]*v[1]-u[1]*v[0]),u[0]*v[0]+u[1]*v[1]))
class Bad(Exception): pass
def need(c,m):
    if not c: raise Bad(m)
def test(X):
    global minsl
    n=len(X); V=range(n)
    def cr(e,f):
        a,b=e;c,dd=f
        if a in f or b in f: return False
        return o(X[a],X[b],X[c])*o(X[a],X[b],X[dd])<0 and o(X[c],X[dd],X[a])*o(X[c],X[dd],X[b])<0
    k=lambda i,j:(i,j) if i<j else (j,i)
    allp=[(i,j) for i in V for j in range(i+1,n)]
    S=[e for e in allp if d(X[e[0]],X[e[1]])<R]; Sset=set(S)
    if all(o(X[0],X[1],X[i])==0 for i in V): return
    nb={e:[f for f in S if cr(e,f)] for e in S}
    for e in S:                                   # Lemmas 5,6
        need(len(nb[e])<=2,'L6')
        if len(nb[e])==2: need(set(nb[e][0])&set(nb[e][1]) and not cr(*nb[e]),'L5')
        for f in nb[e]:                           # Lemma 2 incl. boundary
            q=[e[0],f[0],e[1],f[1]]; s=1 if o(X[q[0]],X[q[1]],X[q[2]])>0 else -1
            for z in V:
                if z not in q: need(not all(s*o(X[q[i]],X[q[(i+1)%4]],X[z])>=0 for i in range(4)),'L2')
    comps=[];seen=set()
    for e in S:
        if nb[e] and e not in seen:
            c=[e];seen.add(e)
            for x in c:
                for f in nb[x]:
                    if f not in seen: seen.add(f);c.append(f)
            comps.append(c)
    crossed=lambda s:[f for f in S if cr(s,f)]
    A=[];L={};bad=Counter();badc={}
    for c in comps:
        s=len(c); ends=[e for e in c if len(nb[e])==1]
        need(ends or s>=5,'cycle<5')
        cur=[rng.choice(ends or c)]
        while len(cur)<s: cur.append(next(f for f in nb[cur[-1]] if f not in cur))
        AC=cur[0::2] if ends else cur[0:2*(s//2):2]; b=0
        st[('path' if ends else 'cycle')+str(s)]+=1
        for g in AC:
            for x in g:
                y=g[0]+g[1]-x
                ok=[e for e in nb[g] if not crossed(k(x,e[0])) and not crossed(k(x,e[1]))]
                for e in nb[g]:                       # Lemma 8
                    for p in e:
                        q=e[0]+e[1]-p
                        for f in crossed(k(x,p)): need((cr(f,g) and q in f) or (cr(f,e) and y in f),'L8')
                if ok:
                    e=rng.choice(ok); 
                    for p in e: L.setdefault(k(x,p),[]).append((x,g,e))
                else: bad[x]+=1;b+=1; need(len(nb[g])==1,'L9a')
        need(s-len(AC)<=1.5*len(AC)-.75*b,'(4)'); need(b<=(0 if (not ends or s==2) else 1 if s%2==0 else 2),'L9 count'); st['bad']+=b; A+=AC
    A_=set(A);N=[e for e in S if nb[e] and e not in A_];H=[e for e in S if not nb[e]]+A
    fixed=set(H)|set(L)
    for e,f in itertools.combinations(fixed,2): need(not cr(e,f),'H u L crossing')
    through=lambda e:any(z not in e and o(X[e[0]],X[e[1]],X[z])==0 and d(X[z],X[e[0]])+d(X[z],X[e[1]])<d(X[e[0]],X[e[1]])+1e-9 for z in V)
    for e in fixed: need(not through(e),'point on a segment of H u L')
    D=set(fixed); rest=[e for e in allp if e not in D]; rng.shuffle(rest)
    for e in rest:
        if not through(e) and not any(cr(e,f) for f in D): D.add(e)
    # hull points incl collinear
    hull=[i for i in V if any(all(o(X[i],X[j],X[z])>=0 for z in V) for j in V if j!=i and not any(z not in(i,j) and o(X[i],X[j],X[z])==0 and (X[z][0]-X[i][0])*(X[j][0]-X[i][0])+(X[z][1]-X[i][1])*(X[j][1]-X[i][1])<0 and False for z in V))]
    h=len(hull); need(len(D)==3*n-3-h,'edge count %d %d %d'%(len(D),n,h))
    def apex(e):
        r=[]
        for s in(1,-1):
            c=[z for z in V if z not in e and s*o(X[e[0]],X[e[1]],X[z])>0 and k(z,e[0]) in D and k(z,e[1]) in D]
            c=[z for z in c if not any(w not in e and w!=z and s*o(X[e[0]],X[e[1]],X[w])>=0 and s*o(X[e[1]],X[z],X[w])>=0 and s*o(X[z],X[e[0]],X[w])>=0 for w in V)]
            need(len(c)<=1,'apex'); r+=c
        return r
    while True:                                  # my own flips: any locally shortening flip outside H u L
        done=True
        for e in list(D):
            if e in fixed: continue
            a=apex(e)
            if len(a)==2 and cr(e,k(*a)):
                if all(ang(X[z],X[e[0]],X[e[1]])>=120 for z in a): st['claimA situations']+=1; need(d(X[a[0]],X[a[1]])<d(X[e[0]],X[e[1]]),'flip longer')
                if d(X[a[0]],X[a[1]])<d(X[e[0]],X[e[1]])-1e-9: D.remove(e);D.add(k(*a));st['flips']+=1;done=False
        if done: break
    ap={e:apex(e) for e in D}; long=[e for e in D if d(X[e[0]],X[e[1]])>=R]; m=len(long)
    need(len(S)==len(D)-m+len(N),'(5)')
    for e in long:
        w=[z for z in ap[e] if ang(X[z],X[e[0]],X[e[1]])>=120]; need(len(w)<=1,'Claim A')
        if e in L:
            st['long L']+=1; st['long L with a wide angle']+=len(w)
            for x,g,q in L[e]:
                y=g[0]+g[1]-x
                for z in ap[e]:
                    if o(X[e[0]],X[e[1]],X[z])*o(X[e[0]],X[e[1]],X[y])>0: need(ang(X[z],X[e[0]],X[e[1]])<120,'Claim A side')
    tr={tuple(sorted((e[0],e[1],z))) for e in D for z in ap[e]}; TT=Counter()
    need(len(tr)==2*n-2-h,'triangles')
    for t in tr:
        for i in range(3):
            if ang(X[t[i]],X[t[i-1]],X[t[i-2]])>=120: TT[t[i]]+=1
    deg=Counter(x for e in D if e not in A_ for x in e)
    for x in V:
        if x in hull: need(deg[x]>=2,'B hull')
        else:
            need(deg[x]+bad[x]+TT[x]>=4,'Claim B'); st['B tight']+=deg[x]+bad[x]+TT[x]==4
            st['B tight with bad']+=(deg[x]+bad[x]+TT[x]==4 and bad[x]>0)
    need(2*len(A)<=2*(n-3)+sum(bad.values())+m,'|A|'); sl=4.5*n-7.5-h-.25*m-len(S); need(sl>=-1e-9,'final')
    minsl=min(minsl,(4.5*n-10.5-len(S))/n); st['sets']+=1; st['T']+=sum(TT.values()); st['collinear hull']+=any(o(X[a],X[b],X[c])==0 for a,b,c in itertools.combinations(hull,3))
J=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'crystals.json')));s=J['scale']
C=[([a/s for a in c['A']],[a/s for a in c['B']],[[a/s for a in p] for p in c['P']]) for c in J['crystals']]
C+=[((1,0),(0,1),[(0,0)]),((1.2,0),(0,1.2),[(0,0)]),((1.0,0),(.5,.75**.5),[(0,0)]),((1.3,0),(.3,1.1),[(0,0)])]
def patch():
    A,B,P=rng.choice(C); m=6 if len(P)==1 else 2; nz=rng.choice([0,0,1e-3,.02,.08,.15,.25])
    Y=[(x+i*A[0]+j*B[0],y+i*A[1]+j*B[1]) for i in range(-m,m+1) for j in range(-m,m+1) for x,y in P]
    c=(rng.uniform(-1,1),rng.uniform(-1,1)); r=rng.uniform(1.5,3.2); Y=[p for p in Y if d(p,c)<r]; f=1+rng.random()*nz
    Y=[(p[0]*f+rng.gauss(0,nz/3 if nz else 0),p[1]*f+rng.gauss(0,nz/3 if nz else 0)) for p in Y]; rng.shuffle(Y)
    q=rng.choice([0,0,.1,.25,.4]); Z=[]
    for p in Y:
        if rng.random()>=q and all(d(p,z)>=1-1e-12 for z in Z): Z.append(p)
    return Z
def grow():
    n=rng.randint(5,20); t=rng.uniform(1.62,1.7319)       # trapezoid 1,1,1 with diagonals t: fourth side t^2-1
    a=t*t-1; hh=math.sqrt(1-((a-1)/2)**2); X=[(0,0),(a,0),((a+1)/2,hh),((a-1)/2,hh)] if rng.random()<.6 else [(0,0)]
    sg=rng.choice([0,.02,.1,.3]); tr=0
    while len(X)<n and tr<4000:
        tr+=1; b=rng.choice(X)
        if len(X)>1 and rng.random()<.9:
            c=rng.choice(X); D=d(b,c); r1=1+abs(rng.gauss(0,sg));r2=rng.choice([1+abs(rng.gauss(0,sg)),rng.uniform(1,1.73)])
            if not(.5<D<r1+r2 and D>abs(r1-r2)): continue
            u=(D*D+r1*r1-r2*r2)/2/D; v=math.sqrt(max(0,r1*r1-u*u))*rng.choice([1,-1]); ex,ey=(c[0]-b[0])/D,(c[1]-b[1])/D; p=(b[0]+u*ex-v*ey,b[1]+u*ey+v*ex)
        else: q=rng.random()*6.283;p=(b[0]+math.cos(q),b[1]+math.sin(q))
        if all(d(p,z)>=1-1e-12 for z in X): X.append(p)
    return X
t0=time.time()
while time.time()-t0<T:
    X=rng.choice([patch,grow])()
    if len(X)<3: continue
    try: test(X)
    except Bad as e: print('VIOLATION',e,len(X),'points'); st['violation '+str(e)]+=1; 
    if sum(v for a,v in st.items() if a.startswith('viol'))>3: break
print('test_counting2:',dict(st),'least slack per point',minsl)
if any(a.startswith('viol') for a in st) or st['sets']<1000 and len(sys.argv)<4: print('FAILED'); sys.exit(1)
print('test_counting2: no violation found')
