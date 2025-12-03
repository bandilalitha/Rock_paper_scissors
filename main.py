import random
game1_count=game2_count=draw=0
game1=game2=["rock","paper","scissors"]
num=int(input("enter the number of moves"))
for i in range (1,num,1):
    x=random.choice(game1)
    y=random.choice(game2)
    print(x)
    print(y)
    print("game"+str(i))
    print()
    if((x=="rock" and y=="Scissors") or (x=="paper" and y=="rock") or (x=="scissors" and y=="paper")):
        game1_count+=1
    elif((x=="Scissors" and y=="rock") or (x=="rock" and y=="paper") or (x=="paper" and y=="scissors")):
        game2_count+=1 
    else:
        draw+=1
if(game1_count>game2_count):
    print("game1 won this game") 
elif(game2_count>game1_count):
    print("game2 won the game")
else:
    print("It was a draw game") 
