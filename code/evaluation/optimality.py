"""Independent vertex enumeration for the release's small divisible allocations.

Does not import the production allocator. Rows are rational resource inequalities;
enumerating tight constraint sets checks all vertices, including zero allocation.
The scope/shared-group network must have integral vertices in cents. Otherwise
this verifier explicitly declines to certify its integer optimum.
"""
from fractions import Fraction as F
from itertools import combinations


def linear_solve(matrix, vector):
    n=len(vector)
    augmented=[[F(v) for v in row]+[F(b)] for row,b in zip(matrix,vector)]
    for col in range(n):
        pivot=next((i for i in range(col,n) if augmented[i][col]),None)
        if pivot is None:return None
        augmented[col],augmented[pivot]=augmented[pivot],augmented[col]
        divisor=augmented[col][col]
        augmented[col]=[v/divisor for v in augmented[col]]
        for i in range(n):
            if i==col:continue
            factor=augmented[i][col]
            augmented[i]=[v-factor*w for v,w in zip(augmented[i],augmented[col])]
    return tuple(row[-1] for row in augmented)


def certify(candidates,budget_cents,objective,shared=None):
    n=len(candidates)
    if not n:return {"score":(F(0),F(0)),"vertices":1,"allocation":[]}
    if n>6:raise ValueError("Independent vertex enumeration supports at most six candidates")
    constraints=[]
    for i,c in enumerate(candidates):
        unit=[int(j==i) for j in range(n)]
        constraints.extend([(unit,c["cap_cents"]),([-v for v in unit],0)])
    for sid in sorted({c["scope_id"] for c in candidates}):
        group=[int(c["scope_id"]==sid) for c in candidates]
        cap=next(c["scope_cap_cents"] for c in candidates if c["scope_id"]==sid)
        constraints.append((group,cap))
    constraints.append(([1]*n,budget_cents))
    if shared:
        constraints.append(([int(c["ad_id"] in shared["ad_ids"]) for c in candidates],shared["cap_cents"]))
    best=None;vertices=set()
    for active in combinations(constraints,n):
        vector=linear_solve([a for a,b in active],[b for a,b in active])
        if vector is None or any(sum(x*v for x,v in zip(a,vector))>b for a,b in constraints):continue
        if any(v.denominator!=1 for v in vector):raise ValueError("Nonintegral vertex needs an integer solver")
        if vector in vertices:continue
        vertices.add(vector)
        value=sum(x*c["yield_per_dollar"]/100 for x,c in zip(vector,candidates))
        score=(value,sum(vector)) if objective in ("net_value","max_confirmed_outcomes") else (sum(vector),value)
        if best is None or score>best[0]:best=(score,vector)
    return {"score":best[0],"vertices":len(vertices),"allocation":[int(v) for v in best[1]]}


def booking_menu(request, limits, spending, metrics):
    """Recover signed legs by market, independently of planner ordering."""
    import re
    text=request["question"]
    singles={}
    package={}
    regions={}
    for sentence in text.split(". "):
        if "expected uninstall" in sentence:
            price,aid,market,q,d,n=re.search(r"\$(\d+) on (ad_\d+) in (.+?) for (\d+).*?from (\d+) installs with (\d+)",sentence).groups()
            key=next(k for k,v in limits.items() if k[1]==aid and v[0]==market)
            regions[market]=key
            singles[key]=tuple(map(int,(price,q,n,d)))
        elif "bundle: spend" in sentence:
            for price,market,aid,q in re.findall(r"\$(\d+) on (.+?) (ad_\d+) for (\d+)",sentence):
                key=regions[market]
                if aid!=key[1]:raise ValueError("Bundle ad mismatch")
                package[key]=(int(price),int(q))
        elif "bundle projects" in sentence:
            for n,d,market in re.findall(r"(\d+) (?:uninstall[s]? )?from (\d+) ([\w -]+?) installs",sentence):
                key=regions[market]
                package[key]+=int(n),int(d)
    if len(singles)!=2 or package.keys()!=singles.keys() or any(len(v)!=4 for v in package.values()):
        raise ValueError("Unrecognized signed menu")
    local=re.search(r"(\d+)% uninstall cap in every",text)
    feasible=[]
    for plan in [{},*({k:v} for k,v in singles.items()),singles,package]:
        spend=sum(v[0] for v in plan.values())
        if spend>F(request["budget_usd"]) or any(v[0]>limits[k][1] for k,v in plan.items()):continue
        if local and any(v[2]*100>int(local[1])*v[3] for v in plan.values()):continue
        if sum(v[2]*100 for v in plan.values())>F(request["secondary_limit_pct"])*sum(v[3] for v in plan.values()):continue
        feasible.append((sum(v[1] for v in plan.values()),-spend,plan))
    q,amount,best=max(feasible,key=lambda item:item[:2])
    projected={(m["scope"]["scope_id"],m["ad_variant_id"]):(v["orders"],v["uninstalls"],v["installs"])
               for m in metrics if (v:=m.get("signed_projection"))}
    return {"menus_checked":5,"optimal":dict(spending)=={k:v[0] for k,v in best.items()}
            and projected=={k:v[1:] for k,v in best.items()}}
