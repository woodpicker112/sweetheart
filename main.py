import json,os,re
m={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
w=re.compile(r'\w+').findall
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
n,g,h,s=d.values()
v={x.lower()for x in w(s)if len(x)>2}
r=[];l=''
for x in h:
 if x[0]=='u':
  t=x[6:]
  if{y.lower()for y in w(t)if len(y)>2}&v:r+=[y for y in w(t)if y[0].isupper()and y!='I']
 else:l=x[11:]
p='Oh '+n+', '+m[g]+'.'
if r:p+=' I remember '+', '.join(r)+'.'
if len(p)>400:p=n+', '+m[g]+' '+' '.join(r)
if w(p.lower())==w(l.lower()):p+=' yes'
b=[x for x in w(s)if x[0].isupper()and x!='I']
os.makedirs('/output',0o777,1)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':b})+'\n')
