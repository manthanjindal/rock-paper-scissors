import random
options = ("rock" , "paper" , "scissors")
player = None
computer = random.choice(options)

#player score
ps = 0
#computer score
cs = 0

rounds = int(input("How many rounds do you wanna play? (enter odd numbers only)"))

while rounds>0:
    player = input("Enter a choice (rock, paper, scissors): ")
    if player in options:
        if player == 'rock':
            if computer == 'scissors':
                print('You Win')
                ps += 1
                rounds -=1 
            elif computer == 'paper':
                print("Computer wins")
                cs += 1
                rounds -=1 
            else:
                print("Draw")
                rounds -=1 

        elif player == 'paper':
            if computer == 'rock':
                print('You Win')
                ps += 1
                rounds -=1 
            elif computer == 'scissors':
                print("Computer wins")
                cs += 1
                rounds -=1 
            else:
                print("Draw")
                rounds -=1 
        else:
            if computer == 'paper':
                print('You Win')
                ps += 1
                rounds -=1 
            elif computer == 'rock':
                print("Computer wins")
                cs += 1
                rounds -=1 
            else:
                print("Draw")
                rounds -=1 
    else:
        print("Invalid Choice\npick again from the options")

print(f"\n-------Score-------\nplayer : {ps}\ncomputer : {cs}\n")
if cs>ps:
    print("Computer Wins!")
else:
    print("You win!\n")