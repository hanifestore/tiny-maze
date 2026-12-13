import os,re
f,=os.listdir('/input');a=re.split(r'.* .*',open('/input/'+f).read())[1:];o=open('/output/'+f[:-2]+'out','w')
for n in a:
 w=n.find('\n',1);n+='\n'*w;v={n.find('S'):0};q=[*v]
 for i in q:
  for j in i+1,i-1,i+w,i-w:
   if n[j]>'#'and j not in v:v[j]=v[i]+1;q+=j,
 print(v.get(n.find('E'),-1),file=o)
