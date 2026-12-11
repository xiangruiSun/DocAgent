import json,glob,sys,math,csv,collections
from math import comb
C,O,F=sys.argv[1:4]
ARMS=["source_only","static_stale","selective_stale","adaptive_stale"]
def load(root):
    sm={}
    for f in glob.glob(f"{C}/{root}/*/runs/*/*/*/summary.json"):
        d=json.load(open(f)); k=(d["instance_id"],d["arm"])
        if k not in sm or d["finished_at"]>sm[k]["finished_at"]: sm[k]=d
    return sm
def rows(path): return {json.loads(l)["instance_id"]:json.loads(l) for l in open(path)}
def wil(k,n,z=1.96):
    p=k/n; c=(p+z*z/2/n)/(1+z*z/n); h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return [round(100*(c-h),1),round(100*(c+h),1)]
def write(name,res,sm,arms):
    with open(f"{O}/{name}","w",newline="") as h:
        w=csv.writer(h,lineterminator="\n"); w.writerow(["instance_id","arm","attempt_id","terminal_state","grading","actions","checks","input_tokens","output_tokens","patch_bytes","solve_s"])
        for i in sorted(res):
            for a in arms:
                s=sm[(i,a)]; w.writerow([i,a,s["attempt_id"],s["status"],res[i][a],s["actions_used"],s["counters"]["checks"],s["usage"]["input_tokens"],s["usage"]["output_tokens"],s["patch"]["bytes"],round(s["timing"]["solve_ms"]/1000,1)])
def table(res,sm,arms):
    n=len(res); out={}
    for a in arms:
        r=sum(res[i][a]=="resolved" for i in res); u=sum(res[i][a]=="unresolved" for i in res); ss=[sm[(i,a)] for i in res]
        out[a]={"issues":n,"resolved":r,"rate_pct":round(100*r/n,1),"wilson95_pct":wil(r,n),"patch_unresolved":u,"no_patch":n-r-u,
                "mean_actions":round(sum(s["actions_used"] for s in ss)/n,1),"mean_checks":round(sum(s["counters"]["checks"] for s in ss)/n,2),
                "input_tokens":sum(s["usage"]["input_tokens"] for s in ss),"output_tokens":sum(s["usage"]["output_tokens"] for s in ss)}
    return out
def pair(ra,a,rb,b,ids):
    x=sum(ra[i][a]=="resolved" and rb[i][b]!="resolved" for i in ids); y=sum(rb[i][b]=="resolved" and ra[i][a]!="resolved" for i in ids)
    both=sum(ra[i][a]=="resolved" and rb[i][b]=="resolved" for i in ids); n=len(ids); m=x+y
    p=min(1,2*sum(comb(m,k) for k in range(0,min(x,y)+1))/2**m); d=(x-y)/n; se=math.sqrt(m-(x-y)**2/n)/n
    return {"issues":n,"both":both,"first_only":x,"second_only":y,"neither":n-both-m,"diff_points":round(100*d,1),"wald95_points":[round(100*(d-1.96*se),1),round(100*(d+1.96*se),1)],"sign_test_p":round(p,3)}
api=rows(F+"/results/api_four.jsonl"); oll=rows(F+"/results/ollama_full.jsonl")
sa=load("nat"); so=load("oll")
write("api_per_issue.csv",api,sa,ARMS); write("ollama_adaptive_per_issue.csv",oll,so,["adaptive_stale"])
team={}
for r in csv.DictReader(open(F+"/results/team_per_issue.csv")): team.setdefault(r["instance_id"],{})[r["arm"]]=("resolved" if r["outcome"]=="resolved" else r["grading"])
ids=sorted(api); ids292=[i for i in ids if i!="sympy__sympy-18057"]
S={"api":{"backend":sa[(ids[0],"adaptive_stale")]["backend"],"arms":table(api,sa,ARMS),
          "paired":{f"{a}__vs__{b}":pair(api,a,api,b,ids) for a,b in [("adaptive_stale","static_stale"),("selective_stale","static_stale"),("adaptive_stale","selective_stale"),("adaptive_stale","source_only"),("static_stale","source_only"),("selective_stale","source_only")]}},
   "ollama_adaptive":{"backend":so[(ids[0],"adaptive_stale")]["backend"],"arms":table(oll,so,["adaptive_stale"]),
          "resolved_on_292_graded_in_full_run":sum(oll[i]["adaptive_stale"]=="resolved" for i in ids292),
          "paired_against_full_run_combined_292":{f"adaptive_stale__vs__{b}":pair(oll,"adaptive_stale",team,b,ids292) for b in ["static_stale","selective_stale","source_only"]}},
   "ollama_vs_api_same_arm_293":{a:pair(team if a!="adaptive_stale" else oll,a,api,a,ids) for a in ARMS}}
json.dump(S,open(f"{O}/summary.json","w"),indent=1); print(json.dumps(S,indent=1))
