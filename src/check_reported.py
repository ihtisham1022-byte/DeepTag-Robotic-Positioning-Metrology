from pathlib import Path
import csv, math, json
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'data/reported'/name).open() as f: return list(csv.DictReader(f))
a=read('table3_static.csv'); b=read('table5_budget.csv')
result={'mean_W50_mm':sum(float(r['mean_W50_mm']) for r in a)/len(a),'mean_p95_mm':sum(float(r['p95_W50_mm']) for r in a)/len(a),'rss_rounded_budget_mm':math.sqrt(sum(float(r['standard_contribution_mm'])**2 for r in b)),'reported_variance_percent_sum':sum(float(r['variance_percent']) for r in b)}
(root/'results'/'reported_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
