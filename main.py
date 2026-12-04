import json,os,re
W=re.compile(r"[^\W_]+").findall
N=lambda s:[w for w in W(s)if w[0].isupper()and w!="I"]
f=[x for x in os.listdir("/input")if x.endswith(".in")][0]
d=json.load(open("/input/"+f))
n,m,h,g=d["name"],d["mood"],d["history"],d["message"]
w={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"woohoo","lonely":"together","bored":"game"}[m]
v={x.lower()for x in W(g)if len(x)>2}
c=[]
for s in h:
 if s.startswith("user: "):
  t=s[6:]
  if v&{x.lower()for x in W(t)if len(x)>2}:c+=N(t)
r=[]
for x in c:
 if x not in r:r.append(x)
p=n+", "+w+"! "+(("Tell me more about "+", ".join(r)+".")if r else"I'm right here, listening closely.")
l=[s[11:]for s in h if s.startswith("companion: ")]
if l and[w.lower()for w in W(p)]==[w.lower()for w in W(l[-1])]:p+=" Again!"
e=[]
for x in N(g):
 if x not in e:e.append(x)
os.makedirs("/output",exist_ok=True)
open("/output/"+f[:-3]+".out","w").write(json.dumps({"reply":p,"remember":e[:10]})+"\n")
