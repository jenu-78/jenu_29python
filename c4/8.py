def compare(S1, S2, n):
   if S1[:n] == S2[:n]:
      return True
   else:
      return False
S1 = input("Enter first string: ")
S2 = input("Enter second string: ")
n = int(input("Enter no of characters: "))
if compare(S1, S2, n):
   print("First", n ,"characters are same")
else:
   print("First", n ,"characters are different")