print("press 1 for +")
print("press 2 for -")
print("press 3 for *")
print("press 4 for /")
choice=int(input("enter a numb for your caclulation"))
if choice==1:
    a=float(input("enter a number"))
    b=float(input("enter another number"))
    c=a+b
    print(c)
elif choice==2:
    d=float(input("enter a number"))
    e=float(input("enter another number"))
    f=d-e
    print(f)
elif choice==3:
    g=float(input("enter a number"))
    h=float(input("enter another number"))
    i=g*h
    print(i)
elif choice==3:
    j=float(input("enter a number"))
    k=float(input("enter another number"))
    l=j/k
    print(l)
else:
    print("option not in the calculator")