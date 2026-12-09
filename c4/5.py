power = lambda n: 2 ** n
n = int(input("Enter no of terms: "))
for i in range(n):
   print(power(i), end=" ")