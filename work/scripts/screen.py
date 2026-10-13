import json,re,sys,os
S=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(f"{S}/candidates.json"))
MU=re.compile(r"unlearn|forgett?ing|\bforget\b|concept erasure|erasing|data deletion|certified removal|right to be forgotten",re.I)
XAI=re.compile(r"explainab|interpretab|attribution|saliency|salient|influence function|sparse autoencoder|\bSAEs?\b|mechanistic|circuit|probing|\bprobes?\b|locali[sz]|knowledge neuron|concept activation|grad-?cam|\bshap\b|\blime\b|residual knowledge|knowledge trace|representation|neuron|expert",re.I)
for x in d:
    t=(x["title"] or "")+" "+(x.get("abstract") or "")
    x["mu"]=bool(MU.search(t)); x["xai"]=bool(XAI.search(t))
    x["mu_title"]=bool(MU.search(x["title"] or ""))
core=[x for x in d if x["mu"] and x["xai"]]
print("total",len(d),"mu",sum(x["mu"] for x in d),"mu&xai",len(core), "mu_title&xai", sum(1 for x in core if x["mu_title"]))
json.dump(d,open(f"{S}/candidates.json","w"),indent=1)
