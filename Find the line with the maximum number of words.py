d={}
l=1
with open("practice.txt","r") as f:
    for lin in f:
        c=0
        a=lin.split()
        for i in a:
            c=c+1
        
        d[l]=c
        l=l+1
        
p=0
h=""

for i,j in d.items():
    if j>p:
        p=j
        h=i
print(f"{p}:{h}")