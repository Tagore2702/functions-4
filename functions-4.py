#variable length arguments
'''the variable length arguments are autometically stored in tuples and we use star(*) arguments'''
'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6,7,8)
d=[3,4,5,6,7,8,9]
check(*d)
e={10,20,30,40}
check(*e)
f={"name":"munna","course":"python"}
check(*f)'''

'''def check1(*a):
    d=1       #creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d+=i
            print(d)
check1(1,2,3,4,5)
check1(1,2,3.4,4.2,5)
check1(1,2,3.4,4.2,5,"munna")'''

#** args(kwargs)
'''def check2(**a):
    print(a)
    print(type(a))
check2()
details={"idnos":[10,20,30],
         "names":["munna","likki","ram"],
         "status":["p","a","p"]}
check2(**details)'''

'''def check2(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
details={"idnos":[10,20,30],
         "names":["munna","likki","ram"],
         "status":["p","a","p"]}
check2(**details)'''
#both * and ** usage
'''def final(*a,**b):
    d=2
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(2,3,4,5,4.3,2.3)
final(*data)
details={"idnos":[10,20,30],
         "names":["munna","likki","ram"],
         "status":["p","a","p"]}
final(**details)
final(*data,**details)'''
#assci
#chr
'''a=chr(76)
print(a)
b=chr(65)
print(b)
c=chr(90)
print(c)'''
#ord
'''a=ord("a")
print(a)
b=ord("z")
print(b)'''
'''for i in range(65,91):
    print(chr(i),end=" ")'''
a=input("enter the name:")
for i in a:
    print(i,"-",ord(i))


    
