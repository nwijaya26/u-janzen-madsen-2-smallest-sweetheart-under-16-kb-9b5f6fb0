import json as j,re,glob
W=lambda s:re.findall(r'[^\W_]+',s)
f=glob.glob('/input/*.in')[0]
d=j.load(open(f,'rb'))
g=W(d['message'])
m={w.lower()for w in g if w[2:]}
r=[];q=''
for x in d['history']:
 if x[0]=='c':q=x[11:]
 if x[0]=='u':
  t=x[6:]
  if any(w[2:]and w.lower() in m for w in W(t)):r+=[w for w in W(t)if w[0].isupper() and w not in r]
c='yay hug nap calm vent hype alone game'.split()['hap sad tir anx ang exc lon bor'.split().index(d['mood'][:3])]
s=d['name']+' '+c+' '+('i '+' '.join(r)if r else 'more')
if q and W(s.lower())==W(q.lower()):s+=' x'
e=[*dict.fromkeys(w for w in g if w[0].isupper())]
j.dump({'reply':s,'remember':e},open('/output/%s.out'%f[7:-3],'w'))
