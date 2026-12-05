import json as j,os,re
F=re.compile(r"\w+").findall
D={'ap':'yay','ad':'hug','ir':'nap','nx':'safe','ng':'vent','xc':'hype','on':'alone','or':'game'}
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
def N(s):return[w for w in F(s)if w[0].isupper()and w!='I']
os.makedirs(O,exist_ok=1)
for f in os.listdir(I):
 c=j.load(open(I+'/'+f));n,mo,hs,ms=c.values();g={w.lower()for w in F(ms)if len(w)>2};r=[];L=''
 for h in hs:
  if h[0]=='u'and g&{w.lower()for w in F(h[6:])if len(w)>2}:r+=N(h[6:])
  elif h[0]=='c':L=h[11:]
 p='Oh '+n+', '+D[mo[1:3]]+'!'
 if r:p+=' I remember '+' and '.join(r)+'.'
 if L and F(p.lower())==F(L.lower()):p+=' again'
 j.dump({'reply':p,'remember':N(ms)},open(O+'/'+f[:-3]+'.out','w'))
