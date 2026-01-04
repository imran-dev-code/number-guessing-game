from tkinter import *
from random import randint
def check_number():
    try:
        user_number = int(ask_entry.get())
        ask_entry.delete(0, END)
    except ValueError:
        result_label.config(text="Please enter a valid integer between 1 and 100.")
        
        return

    if not 1 <= user_number <= 100:
        result_label.config(text="Please enter a valid number between 1 and 100.")
        return

    guess = randint(1, 100)
    if guess < user_number:
        result_label.config(text=f"Your number is higher than {guess}")
    elif guess > user_number:
        result_label.config(text=f"Your number is lower than {guess}")
    else:
        result_label.config(text=f"You guessed correctly! {guess}")
    #play_again_btn.grid(row=5, column=0, pady=20)


win=Tk()
win.title("number guess game")
win.config(background="lightblue")
win.geometry("500x400")
win.resizable(False,False)

Label(win,text="number guess game",font=("Impact ",30),bg="lightblue",fg="white").grid(row=0,column=0)

ask_label=Label(win,text="enter your number between 1 to 100:",font=("Arial",15),bg="lightblue")
ask_label.grid(row=1,column=0,pady=20)

ask_entry=Entry(win,font=("Arial",15))
ask_entry.grid(row=2,column=0,ipadx=10,ipady=10)
ask_entry.bind("<Return>", lambda event: check_number())

enter=Button(win,text="enter",font=("Impact",20),bg="lightgreen", command=check_number)
enter.grid(row=3,column=0,pady=20)

result_label=Label(win,text="",font=("Arial", 15), bg="lightblue")
result_label.grid(row=4, column=0, pady=10)




win.mainloop()