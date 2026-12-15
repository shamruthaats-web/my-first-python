old=[1,2,2,3,1,4,3]
new=[]
for i in old:
    if i not in new:
        new.append(i)
print(new)