import json, sys
c = json.load(open("/Users/saifraza/Downloads/explainable-machine-unlearning/work/verify/candidates.json"))
a, b = int(sys.argv[1]), int(sys.argv[2])
last = None
for x in c[a:b]:
    if x["sentence"] != last:
        print(f"\n=== S: {x['sentence'][:420]}")
        last = x["sentence"]
    print(f"-- [{x['id']}] {x['key']} ({x['kind']}, {x['n_keys']} keys)")
    if x["passages"] is None:
        print("   NO FULL TEXT"); continue
    for j, p in enumerate(x["passages"][:3]):
        print(f"   p{j} ({p['score']}): {p['text'][:430]}")
