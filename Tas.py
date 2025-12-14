import random
i=1
while True:
    a=random.randint(1,6)
    b=int(input("pls guess the number->"))
    if a==b:
        print(f"you win after {i} try")
        break
    else:
        print("try again")
        i=i+1