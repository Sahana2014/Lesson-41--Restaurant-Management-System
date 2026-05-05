import tkinter as tk
from tkinter import ttk, messagebox
import random

class RockPaperScissorsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock, Paper, Scissors Game!")
        self.root.geometry("400x400")

        # Frame to hold widgets
        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Heading label
        ttk.Label(
            frame,
            text="Rock, Paper, Scissors",
            font=("Arial", 20, "bold")
        ).grid(row=0, columnspan=3, padx=10, pady=20)

        # Buttons for user choice (no lambda)
        ttk.Button(frame, text="Rock", command=self.choose_rock).grid(row=1, column=0, padx=10, pady=10)
        ttk.Button(frame, text="Paper", command=self.choose_paper).grid(row=1, column=1, padx=10, pady=10)
        ttk.Button(frame, text="Scissors", command=self.choose_scissors).grid(row=1, column=2, padx=10, pady=10)

        # Label to display result
        self.result_label = ttk.Label(frame, text="", font=("Arial", 14))
        self.result_label.grid(row=2, columnspan=3, padx=10, pady=20)

    # Separate methods for each choice
    def choose_rock(self):
        self.play("rock")

    def choose_paper(self):
        self.play("paper")

    def choose_scissors(self):
        self.play("scissors")

    def play(self, user_choice):
        options = ["rock", "paper", "scissors"]
        computer_choice = random.choice(options)

        # Determine winner
        if user_choice == computer_choice:
            result = f"Both chose {user_choice}. It's a tie!"
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            result = f"You chose {user_choice}, computer chose {computer_choice}. You win!"
        else:
            result = f"You chose {user_choice}, computer chose {computer_choice}. Computer wins!"

        # Display result
        self.result_label.config(text=result)
        messagebox.showinfo("Result", result)

# Main block to run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = RockPaperScissorsApp(root)
    root.mainloop()
