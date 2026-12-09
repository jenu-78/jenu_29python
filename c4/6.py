multiple = lambda n: n * 3
n = int(input("Enter number of terms: "))
for i in range(1, n + 1):
   print(multiple(i), end=" ")