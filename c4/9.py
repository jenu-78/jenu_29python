def add(*args):
   total = 0
   for n in args:
      total += n
   return total
print("Sum:", add(10, 40))
print("Sum:", add(10, 56, 30))
print("Sum:", add(10, 218, 67, 40))
print("Docstring:", add.__doc__)