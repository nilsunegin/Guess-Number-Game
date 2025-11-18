from tkinter import *
import random
from tkinter import messagebox

class GuessNumber:
    def __init__(self):
        self.root = Tk()
        self.root.title("GUESS NUMBER GAME")
        self.root.config(bg="#EE7AE9")

        self.random_number = random.randint(1, 100)
        self.chance = 10

        # labels
        self.label1 = Label(self.root, text="Guess a Number between 1 and 100", bg="#EE7AE9")
        self.label1.pack(pady=10)

        self.label2 = Label(self.root, text=f"You have {self.chance} chances left", bg="#EE7AE9")
        self.label2.pack(pady=10)

        self.entry = Entry(self.root)
        self.entry.pack(pady=10)

        self.btn = Button(self.root, text="Check", command=self.check_number)
        self.btn.pack(pady=10)

        self.result = Label(self.root, text="", bg="#CD96CD", width=25)
        self.result.pack(pady=10)

        self.root.mainloop()

    def check_number(self):
        try:
            n = int(self.entry.get())
        except ValueError:
            messagebox.showwarning("Warning", "Please enter a valid number")
            return

        self.entry.delete(0, END)

        if n < 1 or n > 100:
            messagebox.showwarning("Warning", "Out of range! Enter number between 1 and 100")
            return

        if n == self.random_number:
            self.result.config(text="🎉 You win! 🎉")
            ans = messagebox.askyesno("You Win!", "Do you want to play again?")
            if ans:
                self.restart()
            else:
                self.root.destroy()
            return
        elif n > self.random_number:
            self.result.config(text="Too High!")
        else:
            self.result.config(text="Too Low!")

        self.chance -= 1
        self.label2.config(text=f"You have {self.chance} chances left")

        if self.chance == 0:
            ans = messagebox.askretrycancel("Game Over", f"You lost! The number was {self.random_number}. Retry?")
            if ans:
                self.restart()
            else:
                self.root.destroy()

    def restart(self):
        self.random_number = random.randint(1, 100)
        self.chance = 10
        self.result.config(text="")
        self.label2.config(text=f"You have {self.chance} chances left")

GuessNumber()
