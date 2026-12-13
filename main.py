import os
n=os.listdir('/input')[0]
r=iter(open('/input/'+n).read().split()[1:]);c=''
for d in r:
 o=int(next(r))+1;v='#'.join(next(r)for _ in range(int(d)))+'#'*o;s={v.find('S'):0};b=v.find('E');w=[*s]
 for i in w:
  for a in(i+o,i-o,i+1,i-1):
   if v[a]!='#'and a not in s:s[a]=s[i]+1;w+=[a]
 c+=f'{s.get(b,-1)}\n'
open('/output/'+n[:-2]+'out','w').write(c)