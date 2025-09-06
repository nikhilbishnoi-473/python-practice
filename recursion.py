def show(n):
  if(n == 0):
    return
  print(n)
  show(n-1)
show(5)

def fact(n):
  if(n== 1 or n == 0):
    return 1
  return n * fact(n-1)
print(fact(4))

def natural_number(n):
  if(n ==0):
    return 0
  return  natural_number(n-1)+n
sum= natural_number(5)
print(sum)