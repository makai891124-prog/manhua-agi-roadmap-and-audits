"""Recompute portfolio views, archived T21 comparisons and unit-cost examples offline.
Python >= 3.10, standard library only. Does not run models or contact a service.
"""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RATINGS = ("research", "engineering", "autonomy", "commercial", "openness")
VIEWS = {"goal": (5,4,6,3,2), "science": (9,3,3,2,3), "delivery": (2,6,6,4,2)}


def scores():
    with (HERE/"projects.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len({x["repo"] for x in rows}) == len(rows) == 25
    assert sum(int(x["fork"]) for x in rows) == 4
    assert sum(int(x["stars"]) for x in rows) == 40
    for view, weights in VIEWS.items():
        assert sum(weights) == 20
        for row in rows:
            parts = [int(row[k]) for k in RATINGS]
            assert min(parts) >= 1 and max(parts) <= 5
            assert sum(x*y for x,y in zip(parts, weights)) == int(row[view])
        best = sorted(rows, key=lambda x:-int(x[view]))
        print(view, [(x["repo"], int(x[view])) for x in best if int(x[view]) >= int(best[2][view])])


def traced(path):
    data = {}
    report = json.loads(path.read_text(encoding="utf-8-sig"))
    for run in report["detailed_traces"]:
        arm = data.setdefault(run["arm"], {})
        for t in run["tasks"]:
            k = (t["task_id"],run["seed"])
            assert k not in arm
            arm[k] = t
    a, b = data["current_best"], data["treatment"]
    assert all(x.keys() == a.keys() for x in data.values()) and len(a) == 24
    assert all(a[k]["family"] == b[k]["family"] for k in a)
    assert len({k[0] for k in a}) == 8
    print("Changed outcomes", [k for k in a if a[k]["passed"] != b[k]["passed"]])
    # This rule was chosen after seeing the results. NOT an independent trial.
    data["posthoc_table_only"] = {
        k: (b[k] if a[k]["family"] == "tabular_schedule_reducer" else a[k]) for k in a
    }
    for label, arm in data.items():
        p,c,t,s = (sum(x[f] for x in arm.values()) for f in
                   ("passed","calls_used","model_tokens","elapsed_seconds"))
        print(label, p,c,t,round(s,3), "calls/pass",round(c/p,3),"tokens/pass",round(t/p,2))
        for family in sorted({x["family"] for x in arm.values()}):
            samples = [x for x in arm.values() if x["family"]==family]
            print(" ", family, [sum(x[k] for x in samples) for k in
                                ("passed","calls_used","model_tokens")])


def costs():
    # Illustrations in CNY per 1000 submitted jobs. No retries or fixed API fees.
    for name, inp, out in (("DS-quiet",1,4),("DS-peak",2,8),("Qwen",1.2,7.2)):
        bill = 8*inp + 2*out
        print(name, bill, "per pass at 70%", round(bill/700,5))
    for wall in (60,300):
        hours = 1000*wall/3600
        energy = hours*0.25*0.6
        capital = hours*8000/6000
        print("local",wall,"s",round(energy,2),round(capital,2),
              "per pass at 70%",round((energy+capital)/700,5))
    print("human",1000*2/60*60)
    print("break-even seconds", [round(3600*(b/1000)/(0.25*0.6+8000/6000),2)
                                  for b in (16,32,24)])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions remain active")
    scores()
    traced(Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parents[1] /
           "manhua_agi_roadmap/receipts/t21_live_3seed_report.json")
    costs()
