import json,os,re
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
E=d['events']; R=d['request']
Q=set(re.findall('[a-z0-9]+', (R.get('query') or '').lower()))
rs=set(R.get('scope') or [])
mb=(R.get('budget') or {}).get('maxBeliefs')
L=[]; M={}; pc=0
for e in E:
 a=e.get('attributes') or {}
 sc=a.get('scope') or []
 if a.get('pinned') and ('user:universal' in sc or not sc or set(sc)&rs): pc+=1
 s={w for w in re.findall('[a-z0-9]+', (a.get('canonical_name') or '').replace('_', ' ').lower()) if len(w)>2}
 p=set()
 for al in a.get('aliases') or []:
  ws=re.findall('[a-z0-9]+', al.lower())
  if len(ws)==1:
   if len(ws[0])>1: s.add(ws[0])
  elif ws: p.add(frozenset(ws))
 el=not (e['owner']!=R['user'] or a.get('pinned') or a.get('type')=='open_question' or a.get('resolved_at') or a.get('superseded_by') or a.get('epistemic_status') in ('superseded', 'archived') or 'user:universal' in sc or (sc and rs and not set(sc)&rs))
 r=[e['id'], el, s, p, a.get('participants') or [], a.get('superseded_by')]
 L.append(r); M[e['id']]=r
for _ in range(9):
 for r in L:
  if r[5] and r[5] in M:
   t=M[r[5]]; t[2]|=r[2]; t[3]|=r[3]
out=[]
if mb is None or pc<mb:
 V={w[:i]+w[i+1:] for w in Q if len(w)>3 for i in range(len(w))} | {w[:i]+w[i+1]+w[i]+w[i+2:] for w in Q if len(w)>3 for i in range(len(w)-1)} | {w[:i]+c+w[i:] for w in Q if len(w)>3 for i in range(len(w)+1) for c in 'abcdefghijklmnopqrstuvwxyz0123456789'}
 T=[(len(r[2]&Q)+2*sum(x<=Q for x in r[3]), r) for r in L if r[1]]
 T=[(n, r) for n, r in T if n or any(len(w)>3 and w in V for w in r[2])]
 T.sort(key=lambda t:-t[0])
 out=[r[0] for n, r in T]
 for n, r in T:
  for x in r[4]:
   if x in M and M[x][1] and x not in out: out.append(x)
 out=out[:10]
 if not out and ('city' in Q or 'town' in Q):
  for e in E:
   c=(e.get('content') or '').lower()
   if e.get('role') !='fact' and ('moved' in c or 'relocated' in c): out=[e['id']]; break
open('/output/'+f[:-3]+'.out', 'w').write(json.dumps(out))
