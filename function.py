def name_fun(a , b):
    sum = a+b
    print(sum)
    return sum
name_fun(3,4)

def hello_f():
    print("hello")
hello_f()
def no_argument(a,b=2):
    print(a+b)
    return(a+b)
no_argument(1)


city= ["fatehabad", "hisar", "sirsa", "jind", "bhavani"]
citys= ["fatehabads", "hisars", "sirsas", "jinds", "bhavanis"]
def list_1(list):
    print(len(list))
print(city[1])
list_1(city)
list_1(citys)
def play_list(list):
    for item in list:
        print(item ,end=" ")
play_list(city)

#-------------factorial-------------
def fact_orial(n):
    fact = 1
    for i in range(1,n +1):
        fact *= i
        print(fact)
fact_orial(5)

def dollor(rupees):
    dollors = rupees * 84
    print(rupees,"dollor", "=", dollors ,"rupees")
dollor(2)