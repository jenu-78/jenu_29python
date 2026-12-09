f1=open("ip.txt","r")
f2=open("op.txt","w")
l=f1.readlines()
for i in range(len(l)):
    if i%2==0:
        f2.write(l[i])
f1.close()
f2.close()
print("Odd lines copied")
f=open("op.txt","r")
print(f.read())
f.close()