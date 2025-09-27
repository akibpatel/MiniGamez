from random import randint
n=randint(1,100)
a=-1
guess=0
while(a!=n):
    guess+=1
    a=int(input('guess the number:'))
    if(a<n):
        print("guess higher")
    else:
        print("guess lower")
print(f"you guess in {guess} number of attempt")
