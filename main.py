import os
from bisect import*
a=os.getenv('MAKEFUN_INPUT_DIR','/input')
b=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(a)[0]
i=map(int,open(a+'/'+f).read().split())
n=next
w=open(f"{b}/{f[:-2]}out",'w')
for _ in[0]*n(i):
 d=[]
 for _ in[0]*n(i):
  j=bisect_left(d,x:=n(i));d[j:j+1]=[x]
 print(len(d),file=w)