from glob import*
from bisect import*
f=glob('/input/*')[0]
g=map(int,open(f).read().split())
o=open('/output/'+f[7:-2]+'out','w')
for _ in[0]*next(g):
 b=[]
 for _ in[0]*next(g):x=next(g);k=bisect_left(b,x);b[k:k+1]=[x]
 print(len(b),file=o)
