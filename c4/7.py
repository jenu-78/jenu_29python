def factorial(n):
   fact = 1
   for i in range(1, n + 1):
      fact *= i
   return fact
n = int(input("Enter no of terms: "))
total = 0
for i in range(1, n + 1):
   total += (i ** i) / factorial(i)
print("Sum of series:", total)