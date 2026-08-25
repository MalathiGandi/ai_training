#task 1

a=input()
print("Hello",a,"!")
b=int(input())
print("you are",b,"years old")

#task 2
a=int(input())
b=int(input())
c=int(input())
print("sum",a+b+c)
print("average",(a+b+c)/3)
if a>b :
    print("a is maximum")
elif b>c:
    print("b is maximum")
else:
    print("c is maximum")
if a<b :
    print("a is minimum")
elif b<c:
    print("b is minimum")
else:
    print("c is minimum")


#task 3
a=int(input())
if a<0:
    print("a is negative")
elif a==0:
    print("a is zero")
else:
    print("a is positive")


#task4
a=101
for i in range(1,a):
    print(i)
    if i%3==0:
        print("AI")
    elif i%5==0:
        print("ML")
    elif i%3==0 and i%5==0:
        print("AI/ML")
    else:
        print(i)

