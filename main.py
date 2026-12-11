import os
from bisect import*
f=os.listdir('/input')[0]
i=map(int,open('/input/'+f).read().split())
n=next
w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*n(i):
 d=[]
 for _ in[0]*n(i):
  j=bisect_left(d,x:=n(i));d[j:j+1]=[x]
 print(len(d),file=w)