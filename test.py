def chek_age(name,age):
    if age >=18:
        print(f"{name} is adult.")
    else:
        print(f"{name} is not adult.")

n=input(int("enter your name:  "))
a=input(int("enter your age:  "))
chek_age(n,a)