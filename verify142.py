import json
w=json.load(open('witness142_6_180.json'))
S=w['set'];k=w['k'];N=w['N']
assert w['size']==len(S)==110
assert len(set(S))==len(S) and all(1<=x<=N for x in S)
s=set(S);bad=[]
for a in range(1,N+1):
    for d in range(1,N):
        if a+(k-1)*d<=N and all(a+i*d in s for i in range(k)): bad.append((a,d))
print(f"k={k} N={N} size={len(S)} bad_APs={bad}")
assert not bad
# derived lower bounds for intermediate N
for NN in range(148,181):
    print(NN,sum(1 for x in S if x<=NN))
# negative control: full interval must contain 6-APs
full=set(range(1,181))
assert any(all(a+i*d in full for i in range(6)) for a in range(1,50) for d in range(1,30))
print("negative control PASS")
print("ALL CHECKS PASS")
