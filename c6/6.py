import csv
f=open("st.csv","r")
r=csv.reader(f)
for i in r:
    print(i[0],i[2])
f.close()