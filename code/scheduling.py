"""Signed experiment scheduling with distinct enrollment and daily capacity."""
from datetime import date, timedelta
import re
from math import ceil
from contracts import cents,money

WORDS={"one":1,"two":2,"three":3}
MONTHS={"January":1,"February":2,"March":3,"April":4,"May":5,"June":6,"July":7,"August":8,"September":9,"October":10,"November":11,"December":12}

def named_date(text,year):
    iso=re.search(r"\b(20\d\d-\d\d-\d\d)\b",text)
    if iso:return date.fromisoformat(iso[1])
    m=re.search(r"("+"|".join(MONTHS)+r") (\d{1,2})",text)
    return date(year,MONTHS[m[1]],int(m[2])) if m else None

def schedule(request,notes,balance):
    year=int(request["as_of"][:4])
    deadline_match=re.search(r"(?:by|deadline|review is on) (?:the )?("+"|".join(MONTHS)+r") (\d{1,2})",request["question"],re.I)
    deadline=named_date(deadline_match[0],year) if deadline_match else None
    if not deadline and re.search(r"readout|settled result",request["question"]):
        deadline=date.fromisoformat(request["decision_deadline"])
    relevant=[n for n in notes if "day zero" in n]
    if not relevant:return []
    note=relevant[0]
    dates=re.search(r"(?:slot is |Start |begins )((?:20\d\d-\d\d-\d\d)|(?:"+"|".join(MONTHS)+r") \d{1,2})",note)
    start=named_date(dates[1],year) if dates else None
    days=re.search(r"(?:Allow|allow) (\w+) (?:more )?days",note)
    lag=int(days[1]) if days and days[1].isdigit() else WORDS.get(days[1].lower(),0) if days else 0
    options=[]
    shared_rate=False
    if "Standard costs" in note:
        for label in ("Standard","Accelerated"):
            section=re.search(label+r" costs \$(\d+) total, needs (\d+).*?(?=\.|$)",note)
            if not section:continue
            s=section[0]
            available=re.search(r"(?:has|have) (\d+) (?:available|approved)",s)
            rate=re.search(r"(?:delivers|deliver) (\d+) per arm per day",s)
            if not available or not rate:continue
            options.append((label,int(section[1])*100,int(section[2]),int(available[1]),int(rate[1])))
    else:
        price=re.search(r"\$(\d+) (?:for each|per) arm",note)
        fees=re.search(r"setup is \$(\d+) once",note)
        required=re.search(r"(?:book|takes) (\d+) (?:distinct )?(?:unique )?eligible",note)
        available=re.search(r"with (\d+) available per arm",note)
        rate=re.search(r"(?:and|assign) (\d+) (?:assigned per arm per day|per arm each day)",note)
        if not rate:
            rate=re.search(r"(\d+) (?:assigned )?(?:in total|total|across both arms) per day",note)
            shared_rate=bool(rate)
        if price and required and available and rate:
            options.append(("signed slot",int(price[1])*200+(int(fees[1])*100 if fees else 0),int(required[1]),int(available[1]),int(rate[1])))
    result=[]
    for label,cost,n,available,rate in options:
        days=ceil((2*n if shared_rate else n)/rate)
        ready=start+timedelta(days=days+lag) if start else None
        record={"slot":label,"estimated_cost_usd":money(cost),"available_for_test_usd":money(balance),
                "fits_budget":cost<=balance,"participants_per_arm":n,"available_per_arm":available,
                "start_date":start.isoformat() if start else None, "daily_capacity":rate, "capacity_basis":"combined" if shared_rate else "per arm",
                "fits_inventory":n<=available,"delivery_days":days,"review_days":lag,
                "result_date":ready.isoformat() if ready else None}
        if deadline:record["fits_deadline"]=ready is not None and ready<=deadline
        record["feasible"]=record["fits_budget"] and record["fits_inventory"] and record.get("fits_deadline",True)
        result.append(record)
    return sorted(result,key=lambda r:(not r["feasible"],-r["participants_per_arm"],r["estimated_cost_usd"]))
