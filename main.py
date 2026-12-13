import os
f=os.listdir('/input')[0]
t=open('/input/'+f).read().split()
i=1;o=''
while t[i:]:
 r,c=map(int,t[i:i+2]);i+=2
 w=c+1;g='#'*w+'#'.join(t[i:i+r])+'#'*w;i+=r
 d={g.find('S'):0};q=[*d]
 for x in q:
  for y in(x-w,x+w,x-1,x+1):
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=f"{d.get(g.find('E'),-1)}\n"
open('/output/'+f[:-2]+'out','w').write(o)
