upper=int(input("Enter the upper limit of the range: "))
lower=int(input("Enter the lower limit of the range: "))
for i in range(lower,upper+1):
    if i%20==0:
        print("Twist")
    elif i%15==0:
        pass
    elif i%5==0:
        print("Fizz")
    elif i%3==0:
        print("Buzz")
    else:
        print(i)