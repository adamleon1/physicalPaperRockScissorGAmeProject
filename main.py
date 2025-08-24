import tkinter as tk
from logic import rps

scores = {"computer":0,"adam":0,"draw":0,'invalid':0}

def rock_fun():
    output = rps("rock")
    scores[output] += 1
    result.config(text=output+str(scores))

def paper_fun():
    output = rps("paper")
    scores[output] += 1
    result.config(text=output+str(scores))

def scissors_fun():
    output = rps("scissors")
    scores[output] += 1
    result.config(text=output+str(scores))


# title
title = tk.Label(text="This is ROCK PAPER SCISSORS")
title.grid(row=0,column=0,columnspan=3)

# buttons textbox and other 
button_rock = tk.Button(text="ROCK",command=rock_fun)
button_rock.grid(row=1,column=0,padx=10,pady=10)
button_paper = tk.Button(text="paper",command=paper_fun)
button_paper.grid(row=1,column=1,padx=10,pady=10)
button_scissors = tk.Button(text="Scissors",command=scissors_fun)
button_scissors.grid(row=1,column=2,padx=10,pady=10)

# result 
result = tk.Label(text ="Result:")
result.grid(row=2,column=0,columnspan=3)








tk.mainloop()


