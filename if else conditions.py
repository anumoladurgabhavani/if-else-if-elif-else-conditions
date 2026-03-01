#if-else conditions by using comparison operators
#<,>,<=,>=,!=,==
a=6
b=8
if a<b:
    print("less")

 
a=6
b=8
if a>b:
    print("less")
else:
    print("true")

a=6
b=8
if a<b:
    print("less")
else:
    print("false")

a=3
b=9
if a!=b:
    print("not equal")
else:
    print("equal")


a=3
b=9
if a==b:
    print("not equal")
else:
    print("equal")

#runtime
a=int(input())
b=int(input())
if a>b:
    print("greater")
else:
    print("true")


#if-else conditions by using logical operators
#and,or,not
a=6
b=12
if a<b and b>a:
    print("true")
else:
    print("false")

a=3
b=7
if a!=b or a==b:
    print("equal")
else:
    print("false")

a=9
b=10
if not b>a:
    print("false")
else:
    print("true")

a=9
b=10
if not b<a:
    print("false")
else:
    print("true")

#runtime
a=int(input())
b=int(input())
if a!=b or a==b:
    print("true")
else:
    print("false")

#if-else conditions by using identify operators
#is,is not
a=int(input("a value"))
if type(a) is int:
    print("true")
else:
    print("false")

a=int(input("a value"))
if type(a) is float:
    print("true")
else:
    print("false")

a=float(input("a value"))
if type(a) is not float:
    print("true")
else:
    print("false")

a=9
b=10
if not b<a:
     print("false")
else:
    print("true")

#membership 
a=[4,5,6,7,8,9,10]
b=int(input("a value"))
if b in a:
    print("the value is",b)
else:
    print("false")
    
a=[4,5,6,7,8,9,10]
b=int(input("a value"))
if b not in a:
    print("the value is",b)
else:
    print("false")
        
#if-elif-else coditions by using identify operators
a=8
b=12
if a<b:
    print("less")
elif b>a:
    print("greater")
else:print("true")   


a=8
b=12
if a>b:
    print("less")
elif b>a:
    print("greater")
else:print("true")

a=8
b=12
if a==b:
    print("less")
elif b<a:
    print("greater")
else:
    print("true")

a=8
b=12
if a==b:
    print("less")
elif b<a:
    print("greater")
elif a<b:
    print("false")
else:
    print("true")

#membership
a=[2,3,4,5,6,7,8]
if 3 in a:
    print("true")
elif 10 not in a:
    print("false")
else:
    print("false")
    
#identify
a=5.8
if type(a) is int:
    print("is int")
elif type(a) is bool:
    print("it is bool")
else:
    print("not correct")

#logical(and,or,not)
a=6
b=12
if a==b and b<a:
    print("true")
elif a<b:
    print("true")
else:("false")   

   
