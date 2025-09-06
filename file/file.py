# f = open("set.py", "r")
# data = f.readline()
# print(data)
# print(type(data))
# f.close()

f= open("file/sample2.txt","a+")
f.write("abc")
f.close()


# import os
# os.remove("file/sample2.txt")

with open("file/practice.txt","w") as f:
    f.write("hello\nworld")
    f.write("\nhello\nworld")

with open("file/practice.txt","r") as f:
    data = f.read()
replaced = data.replace("hello","hi")
print(replaced)
with open("file/practice.txt","w") as f:
    f.write(replaced)


with open("file/practice.txt", "r") as f:
    data = f.read()
    if(data.find("hi") != -1):
        print("found")
    else:
        print("not found")

count = 0
with open("file/practive_num.txt", "r") as f:
    data = f.read()
    nums = data.split(",")
    for val in nums:
        if (int(val) % 2 == 0):
            count += 1
print(count)
