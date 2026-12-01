import json,os,sys,urllib.request  # tiny checkers engine: alpha-beta search, transposition table,
# iterative deepening 6->8 plies under a deterministic 20,000-node budget (never the clock)
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
RC=[(i//4,(i%4)*2+(i//4)%2) for i in range(32)]
IX={p:i for i,p in enumerate(RC)}
PS=[0,5,5,5, 8,10,10,8, 14,18,18,14, 22,28,28,22, 30,36,36,30, 40,46,46,40, 52,58,58,52, 70,70,70,70]
def dirs(p):
    if p=='b': return ((1,-1),(1,1))
    if p=='w': return ((-1,-1),(-1,1))
    return ((1,-1),(1,1),(-1,-1),(-1,1))
def caps(b,sq,p,path,out):
    r,c=RC[sq]; found=False
    for dr,dc in dirs(p):
        m=IX.get((r+dr,c+dc)); l=IX.get((r+2*dr,c+2*dc))
        if m is None or l is None: continue
        q=b[m]
        if q=='.' or q.lower()==p.lower() or b[l]!='.': continue
        found=True
        nb=b[:]; nb[sq]='.'; nb[m]='.'
        crown=(p=='b' and l//4==7) or (p=='w' and l//4==0)
        np=(p.upper() if crown else p)
        nb[l]=np
        if crown: out.append(path+[l])
        else:
            before=len(out); caps(nb,l,np,path+[l],out)
            if len(out)==before: out.append(path+[l])
    return found
def moves(b,side):
    cs=[]; ns=[]
    for sq in range(32):
        p=b[sq]
        if p=='.' or p.lower()!=side: continue
        o=[]; caps(b,sq,p,[sq],o); cs+=o
        r,c=RC[sq]
        for dr,dc in dirs(p):
            l=IX.get((r+dr,c+dc))
            if l is not None and b[l]=='.': ns.append([sq,l])
    return cs if cs else ns
def apply(b,mv,side):
    nb=b[:]; p=nb[mv[0]]; nb[mv[0]]='.'
    for a,z in zip(mv,mv[1:]):
        if abs(a//4-z//4)==2: nb[IX[((RC[a][0]+RC[z][0])//2,(RC[a][1]+RC[z][1])//2)]]='.'
    if p=='b' and mv[-1]//4==7: p='B'
    if p=='w' and mv[-1]//4==0: p='W'
    nb[mv[-1]]=p; return nb
def ev(b):
    s=0
    for i,p in enumerate(b):
        if p=='.': continue
        v=0
        if p=='b': v=100+PS[i]
        elif p=='B': v=175+(10 if 2<=RC[i][1]<=5 and 2<=RC[i][0]<=5 else 0)
        elif p=='w': v=-(100+PS[31-i])
        else: v=-(175+(10 if 2<=RC[i][1]<=5 and 2<=RC[i][0]<=5 else 0))
        s+=v
    return s
N=[0]; TT={}
def search(b,side,d,al,be,ply):
    N[0]+=1
    if N[0]>20000:
        return (ev(b) if side=='b' else -ev(b))
    ms=moves(b,side)
    if not ms: return -100000+ply
    if d<=0:
        # extend captures only
        if any(abs(m[0]//4-m[1]//4)==2 for m in ms):
            d=1
        else:
            return (ev(b) if side=='b' else -ev(b))
    key=(''.join(b),side,d)
    if key in TT: return TT[key]
    best=-10**9
    # order captures first, then promotions/advancement
    ms.sort(key=lambda m: -(len(m)))
    for m in ms:
        v=-search(apply(b,m,side),'w' if side=='b' else 'b',d-1,-be,-al,ply+1)
        if v>best: best=v
        if best>al: al=best
        if al>=be: break
    if N[0]<60000: TT[key]=best
    return best
def choose(pos,legal):
    parts=pos.split(); b=list(parts[0]); side=parts[1]
    want={tuple(IX[(ord(s[i])-97,int(s[i+1])-1)] for i in range(0,len(s),2)):s for s in legal}
    ms=moves(b,side)
    N[0]=0; TT.clear()
    best=None; bv=-10**18
    for depth in (6,8):
        cb=None; cv=-10**18
        for m in ms:
            k=tuple(m)
            if k not in want: continue
            v=-search(apply(b,m,side),'w' if side=='b' else 'b',depth-1,-10**9,10**9,1)
            if v>cv: cv=v; cb=k
        if cb: best=cb; bv=cv
        if N[0]>20000: break
    if best is None: return legal[0]
    return want[best]
def post(path,body):
    req=urllib.request.Request(U+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
    with urllib.request.urlopen(req) as r: return json.load(r)
while True:
    g=post("/game",{})
    if g["status"]=="done": break
    while g["status"]=="your_move":
        g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
