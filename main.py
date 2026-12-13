import os
g=os.listdir('/input')[0];o=open('/input/'+g).read().split()[1:];p=open('/output/'+g[:-2]+'out','w')
while o:
 v=int(o[0]);h=int(o[1])+1;n='#'.join(o[2:v+2])+'#'*h;o=o[v+2:];r=[n.find('S')];s={r[0]: 0}
 for a in r:
  for i in a-h,a+h,a-1,a+1:
    if n[i]>'#'and i not in s:s[i] =s[a]+1;r+=i,
 print(s.get(n.find('E'), -1), file =p)