"""Exact cents allocation with explicit fixed option enumeration."""
import itertools
import re
from fractions import Fraction
from contracts import cents, money, number, shown

def solve(candidates, request, features):
    budget = cents(request["budget_usd"])
    valid = [c for c in candidates if not c["blocks"]]
    alternatives = []
    if features["bundles"]:
        return solve_bundles(candidates, request)
    if features["fixed"]:
        for c in valid:
            price = c.get("booking_price",c["cap"])
            if price <= 0 or price > budget or price>c["cap"]:
                continue
            q = (number(price)/100 * c["q"] / c["spend"]).__floor__()
            score = number(q)
            if request["objective"] == "net_value":
                score = q * c["unit_value"] - number(price)/100
            if score > 0:
                alternatives.append({"allocations": [(c, price)], "score": score, "projected_outcomes": q})
        alternatives.sort(key=lambda a: (-a["score"], sum(x for _,x in a["allocations"]), a["allocations"][0][0]["ad_id"]))
    else:
        # Enumerating fill orders also exposes the strongest alternative order.
        # Current divisible rules are scope caps plus at most one named ad group.
        if request["objective"]=="cost_per_outcome" and not features.get("commit") and valid:
            # A weighted average of yields can only equal the maximum if every funded yield ties.
            peak=max(c["yield"] for c in valid)
            valid=[c for c in valid if c["yield"]==peak]
        for order in itertools.permutations(valid):
            left, scope_spent, group_spent, allocations = budget, {}, 0, []
            for c in order:
                available = min(left, c["cap"], c["scope_cap"]-scope_spent.get(c["scope_id"],0))
                group = features["shared"]
                grouped = group and c["ad_id"] in group["ad_ids"]
                if grouped:
                    available = min(available, group["cents"]-group_spent)
                if available <= 0:
                    continue
                allocations.append((c, available))
                left -= available
                scope_spent[c["scope_id"]] = scope_spent.get(c["scope_id"],0)+available
                if grouped:
                    group_spent += available
            score = sum((number(x)/100*c["yield"] for c,x in allocations), Fraction())
            alternatives.append({"allocations": allocations, "score": score})
        if request["objective"] in ("net_value","max_confirmed_outcomes"):
            alternatives.sort(key=lambda a: (-a["score"], -sum(x for _,x in a["allocations"])))
        else:
            alternatives.sort(key=lambda a: (-sum(x for _,x in a["allocations"]), -a["score"]))
    best = alternatives[0]["allocations"] if alternatives else []
    records = [{"allocation": [(c["ad_id"],c["scope_id"],money(x)) for c,x in a["allocations"]],
                "objective":shown(a["score"]),"projected_outcomes":a.get("projected_outcomes")} for a in alternatives]
    return best, records

def solve_bundles(candidates, request):
    text = request["question"]
    standalone = re.findall(r"([\w– -]+): spend \$(\d+) on (ad_\d+) in ([\w –-]+) for (\d+) qualifying orders from (\d+) installs with (\d+) expected uninstall", text)
    bundle = re.search(r"bundle: spend \$(\d+) on (?:[\w –-]+ )?(ad_\d+) for (\d+) qualifying orders and \$(\d+) on (?:[\w –-]+ )?(ad_\d+) for (\d+)", text, re.I)
    rates = re.search(r"bundle projects (\d+) uninstall from (\d+) ([\w –-]+) installs and (\d+) from (\d+) ([\w –-]+) installs",text,re.I)
    if len(standalone)!=2 or not bundle or not rates:
        raise ValueError("Unsupported bundle grammar")
    options = []
    for _,price,ad,region,q,d,n in standalone:
        c = next(c for c in candidates if c["ad_id"]==ad and c["region"]==region)
        options.append([(c,cents(price),int(q),int(n),int(d))])
    b = bundle.groups()
    regions = {c["region"]:c for (c,_,_,_,_), in options}
    first,second = regions[rates[3]],regions[rates[6]]
    if (first["ad_id"],second["ad_id"])!=(b[1],b[4]):
        raise ValueError("Bundle markets and advertised variants disagree")
    rr = [int(rates[i]) for i in (1,2,4,5)]
    options.append([(first,cents(b[0]),int(b[2]),rr[0],rr[1]),
                    (second,cents(b[3]),int(b[5]),rr[2],rr[3])])
    combinations = [[],options[0],options[1],options[0]+options[1],options[2]]
    local = re.search(r"also a (\d+)% uninstall cap",text)
    alternatives=[]
    for legs in combinations:
        spend=sum(x[1] for x in legs)
        if spend>cents(request["budget_usd"]):continue
        if any(x[1]>x[0]["cap"] or x[1]>x[0]["scope_cap"] for x in legs):continue
        if any(any(b not in ("Secondary limit failed","Secondary metric unresolved") for b in x[0]["blocks"]) for x in legs):continue
        if legs and 100*sum(x[3] for x in legs)>number(request["secondary_limit_pct"])*sum(x[4] for x in legs):continue
        if local and any(100*x[3]>int(local[1])*x[4] for x in legs):continue
        alternatives.append({"allocation":[(x[0]["ad_id"],x[0]["scope_id"],money(x[1])) for x in legs],
                             "objective":sum(x[2] for x in legs),"legs":legs,
                             "projection":[{"ad_id":c["ad_id"],"scope_id":c["scope_id"],"orders":q,
                                            "uninstalls":n,"installs":d} for c,_,q,n,d in legs]})
    alternatives.sort(key=lambda a:(-a["objective"],sum(x[1] for x in a["legs"])))
    selected=[(x[0],x[1]) for x in alternatives[0]["legs"]]
    return selected,[{k:v for k,v in a.items() if k!="legs"} for a in alternatives]
