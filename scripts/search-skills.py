#!/usr/bin/env python3
import json,sys,os,argparse
p=argparse.ArgumentParser();p.add_argument("query",nargs="*");p.add_argument("--category");p.add_argument("--limit",type=int,default=20)
a=p.parse_args();q=" ".join(a.query).lower()
idx=os.path.join(os.path.dirname(__file__),"..","catalog","skills-index.json")
data=json.load(open(idx))
hits=[s for s in data["skills"] if (not a.category or s["category"]==a.category) and (q in s["name"].lower() or q in s["description"].lower() or q in s["category"])]
for s in hits[:a.limit]: print(f'{s["name"]} [{s["category"]}] {s["path"]}\n  {s["description"][:160]}')
print(f'\n{len(hits)} matches / {data["total_skills"]} skills')
