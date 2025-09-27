import random
computer=random.choice([-1,0,1])
yorstr=input("enter your input:")
yodict={"s":1,"w":-1,"g":0}
revdict={1:"s",-1:"w",0:"g"}
you=yodict[yorstr]

print(f"your choice {revdict[you]} \ncomputer choice {revdict[computer]}")

if(computer==you):
    print("game draw")
else:
    if((computer-you)==1 or (computer-you)==-2):
        print("you win")
    else:
        print("computer win")

'''
    if(computer==1  or you==-1):2
        print("computer win")
    elif(computer==1  or you==0):1
        print("you win")
    elif(computer==-1  or you==0):-1
        print("computer win")
    elif(computer==-1  or you==1):-2
        print("you win")
    elif(computer==0  or you==1):-1
        print("computer win")
    elif(computer==0  or you==-1):1
        print("you win")
    else:
        print("error")
        (computer-you)= 1 or -2 you win; (computer-you)= -1 or 2 computer win
    '''

  