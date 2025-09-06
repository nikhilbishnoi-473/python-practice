num = [1,2,3]
for el in num:
    print(el)


tup = ("apple", "banana", "cherry")
for item in tup:
    print(item)

str = "nikhil bishnoi"
for char in str:
    if char =="i":
        print("i found")
        continue
    print(char)
else:
    print("end")

num_2 = (10,20,30,40,50,50)
x= 50
ind = 0
for i in num_2:
    if (i == x):
        print("found at index",ind )
    ind = ind +1