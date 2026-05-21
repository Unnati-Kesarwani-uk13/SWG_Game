'''
Snake Water Gun Game
Snake-Water=Win
Snake-Gun=Lose
Water-Gun=Win

'''

import random
Computer=random.choice([-1,0,1])
youstr=input("Enter your choice: ")
dict={"s":-1,"w":0,"g":1}
you=dict[youstr]
revdict={-1:"Snake",0:"Water",1:"Gun"}
print(f" You chose {revdict[you]} \n Computer chose {revdict[Computer]}")

if(you==Computer):
    print("Game is draw!")
else:
    if(you==-1 and Computer==0):
        print("You Win!")    
    elif(you==-1 and Computer==1):
        print("You Lose!")    
    elif(you==0 and Computer==-1):
        print("You Lose!")    
    elif(you==0 and Computer==1):
        print("You Win!")    
    elif(you==1 and Computer==-1):
        print("You Win!")    
    elif(you==1 and Computer==0):
        print("You Lose!") 
    else:
        print("Something went wrong!")       
 