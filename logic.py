import random


def rps(adam):
    options = ['rock','paper','scissors']
    computer = random.choice(options)
    

    if adam == computer:
        return ('draw')
    elif adam == "rock" and computer =="scissors" or adam == "scissors" and computer == "paper" or adam=="paper" and computer=="rock":
        return  ("adam")
    elif adam == "paper" and computer =="scissors" or adam == "scissors" and computer == "rock" or adam=="rock" and computer=="paper":
        return  ("computer")
    else:
        return 'invalid'

