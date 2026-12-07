#a = 10 #int
#b = 21.4 #float
#c = '12' #str
#word = '''Прислів\'я''' #str
#d = True #bool
#
#print("Hello world!")
#age = input("Скільки тобі років?")
#print(age + "1" ) #Конкатинація - це скеювання двох або більше частимн(стрінгів)
#print(int(age) + 1 )
#
#
## + -
## * /
## // %
## **
#print(5**2)
#a = 5
#b = 3
#print(a/b)
#print(a//b)
#print(a % b)

# > < => =< != ==


print(max(map(float,input("введіть числа").split())))
a,b = map(float,input("введіть числа").split())
if a > b:
    print(a)
elif a < b:
    print(b)
elif a == b:
    print("a=b")


