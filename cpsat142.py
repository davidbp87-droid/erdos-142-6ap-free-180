import sys,time
from ortools.sat.python import cp_model
seeds={
(4,150):[1,2,4,5,6,9,10,11,17,19,21,22,24,26,29,30,32,36,37,38,40,56,60,61,62,65,66,67,69,70,76,77,79,80,81,84,87,89,110,113,115,119,120,121,123,124,126,130,131,132,134,135,141,142,144,145,147,148,149],
(5,120):[1,2,3,4,8,9,11,12,13,14,16,17,18,19,21,22,26,27,28,29,33,34,36,37,38,39,41,42,43,44,46,47,51,52,53,54,58,61,63,66,68,69,71,72,74,76,77,82,84,88,89,92,95,96,97,98,103,104,106,107,108,109,111,112,114,116,117,118,119],
(6,180):[1, 2, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18, 20, 24, 25, 27, 28, 29, 32, 33, 34, 35, 37, 38, 39, 40, 43, 45, 47, 49, 50, 52, 53, 54, 58, 59, 60, 62, 64, 65, 67, 68, 70, 72, 73, 74, 75, 78, 79, 82, 83, 84, 85, 87, 89, 90, 92, 93, 94, 95, 97, 98, 100, 115, 117, 120, 123, 124, 125, 127, 128, 130, 131, 134, 136, 137, 138, 139, 141, 142, 143, 144, 146, 147, 148, 149, 152, 153, 156, 159, 161, 162, 163, 164, 166, 167, 168, 169, 171, 172, 173, 174, 176, 177, 178, 179, 180],
(6,152):[1,2,3,4,5,7,8,9,10,12,13,14,15,17,18,19,20,22,23,24,25,33,34,35,37,38,39,40,42,43,44,45,47,48,49,50,52,57,58,59,60,63,64,65,68,69,70,72,73,74,75,77,82,84,87,88,89,90,93,94,95,97,98,99,100,102,103,105,107,108,109,110,112,114,119,123,124,125,127,128,130,131,132,133,135,136,137,138,140,141,142,143,145,146,147,151],
}
def solve(k,N,target,timelimit):
    m=cp_model.CpModel()
    x=[m.NewBoolVar(f"x{i}") for i in range(N+1)]
    m.Add(x[0]==0)
    for d in range(1,N):
        for a in range(1,N+1):
            if a+(k-1)*d<=N:
                m.Add(sum(x[a+i*d] for i in range(k))<=k-1)
    if target: m.Add(sum(x)>=target)
    else: m.Maximize(sum(x))
    seed=seeds.get((k,N),[])
    for i in range(1,N+1): m.AddHint(x[i],1 if i in seed else 0)
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=timelimit
    solver.parameters.num_search_workers=2
    solver.parameters.log_search_progress=True
    t0=time.time();status=solver.Solve(m)
    print(f"k={k} N={N} target={target} status={status} time={time.time()-t0:.1f}",flush=True)
    if status in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        sel=[i for i in range(1,N+1) if solver.Value(x[i])]
        print("size",len(sel),"set",sel,flush=True)
        import json; json.dump({"k":k,"N":N,"size":len(sel),"set":sel},open(f"witness142_{k}_{N}.json","w"))
        if not target: print("bound",solver.BestObjectiveBound())
if __name__=="__main__":
    solve(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]))
