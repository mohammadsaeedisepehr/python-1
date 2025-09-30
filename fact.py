def fact(f):
    a=1
    for i in range(1,f+1):
        a=a*i
    print(a)
n=int(input("enter the num:  "))
fact(n)
