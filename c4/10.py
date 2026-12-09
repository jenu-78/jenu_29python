def factorial(n):
   fact = 1
   for i in range(1, n + 1):
      fact *= i
   return fact
def permut(n, r):
   return factorial(n)//factorial(n-r)
def comb(n, r):
   return factorial(n)//(factorial(r)*factorial(n-r))
n = int(input("Enter n: "))
r = int(input("Enter r: "))
if n >= 0 and 0 <= r <= n:
   print("Permutation:",permut(n,r))
   print("Combination:",comb(n,r))
else:
   print("Invalid input")