from pathlib import Path
import sys
root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(root))

import json
from itertools import product
from collections import defaultdict
from hashlib import sha256
p=root/"manhua_agi_roadmap/receipts/t21_live_3seed_report.json"
d=json.loads(p.read_text(encoding="utf-8-sig"))
print("sha256(LF)",sha256(p.read_bytes().replace(b"\r\n",b"\n")).hexdigest())
data=defaultdict(dict)
for r in d["detailed_traces"]:
    arm=data[r["arm"]]
    for t in r["tasks"]:
        k=r["seed"],t["task_id"]
        assert k not in arm
        arm[k]=t
assert len(data)==3
tr=data["treatment"]
assert len(tr)==24
for name,arm in data.items():
    assert arm.keys()==tr.keys()
    good=sum(x["passed"] for x in arm.values())
    print(name, good, *(sum(x[k] for x in arm.values()) for k in ("calls_used","model_tokens","cost_used")))
    if arm is tr: continue
    diff=defaultdict(int)
    for (s,j),x in tr.items():
        diff[j]+=int(x["passed"])-int(arm[s,j]["passed"])
    assert len(diff)==8 and sum(diff.values())==1
    null=[sum(v*z for v,z in zip(diff.values(),signs)) for signs in product((-1,1),repeat=8)]
    print(name,sorted(diff.items()),"one/two sided",
          sum(t>=1 for t in null)/len(null),sum(abs(t)>=1 for t in null)/len(null))
    print("leave-one-task-out deltas",sorted((1-x)/21 for x in diff.values()))

receipts=p.parent
states={}
for card in sorted(receipts.glob("T??.json")):
    row=json.loads(card.read_text(encoding="utf-8-sig"))
    assert row.get("id",row.get("card_id"))==card.stem
    states[card.stem]=row["status"]
assert len(states)==22
print("22 cards; other than plain DONE",{k:v for k,v in states.items() if v!="DONE"})
study=json.loads((receipts/"t18_live_report.json").read_text(encoding="utf-8-sig"))
arms=study["conditions"]|study["baselines"]
def answers(row):
    a={t["task_id"]:int(t["passed"]) for t in row["tasks"]}
    assert len(a)==row["total_tasks"]==20 and sum(a.values())==row["total_passed"]
    return a
three=answers(arms["shot_3"])
for arm,row in arms.items():
    a=answers(row)
    assert a.keys()==three.keys()
    delta=[three[k]-a[k] for k in a]
    print(arm, sum(a.values()),"shot_3 gains/losses",delta.count(1),delta.count(-1))
