import random

#Snake Wter Gun or Rock Paper Scissors
def gamewin(comp,you):
    #If Two Values are Equal,Declear a Tie
    if(comp==you):
        return None
    
    #Check all possiblities when computer choose 's'
    elif(comp=='s'):
        if(you=='w'):
            return False
        elif(you=='g'):
            return True
        
    #Check all possiblities when computer choose 'w'
    elif(comp=='w'):
        if(you=='s'):
            return True
        elif(you=='g'):
            return False
        
    #Check all possiblities when computer choose 'g'
    elif(comp=='g'):
        if(you=='s'):
            return False
        elif(you=='w'):
            return True 
    
print("Computer Turn: Snake(s) Water(w) or Gun(g)?")
randNo=random.randint(1,3)
if(randNo==1):
    comp='s'
elif(randNo==2):
    comp='w'
elif(randNo==3):
    comp='g'
# print(f"Computer Choose {comp}") #Es comment ko htane se aap cheting kr skte ho,cpmputer kya choose kr rha h aap phle he dekh skte ho

you=input("Your Turn: Snake(s) Water(w) or Gun(g)?\n")
a=gamewin(comp,you)

print(f"Computer Choose {comp}")
print(f"You Choose {you}") 

if(a==None):
    print("The game is a Tie")
elif(a):
    print("You Win")
else:
    print("You Lose")