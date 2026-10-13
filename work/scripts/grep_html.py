import re,sys,html
p,pat=sys.argv[1],sys.argv[2]
t=open(p,encoding='utf-8',errors='ignore').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S)
t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
seen=0
for m in re.finditer(pat,t,re.I):
    s=t[max(0,m.start()-160):m.end()+160]
    print('...',s,'...\n'); seen+=1
    if seen>=int(sys.argv[3] if len(sys.argv)>3 else 5): break
