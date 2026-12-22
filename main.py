import tkinter as tk
import random

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("650x550")
root.configure(bg="#102A2E")
root.resizable(False, False)

user_score = 0
computer_score = 0

choices = {
    "Rock": "✊",
    "Paper": "✋",
    "Scissors": "✌"
}

def play(user):
    global user_score, computer_score

    computer = random.choice(list(choices.keys()))

    user_label.config(text=choices[user] + "\n" + user)
    computer_label.config(text=choices[computer] + "\n" + computer)

    if user == computer:
        result.config(text="It's a Tie!", fg="#FBBF24")

    elif (user, computer) in [
        ("Rock", "Scissors"),
        ("Paper", "Rock"),
        ("Scissors", "Paper")
    ]:
        user_score += 1
        result.config(text="You Win!", fg="#4ADE80")

    else:
        computer_score += 1
        result.config(text="Computer Wins!", fg="#F87171")

    scoreboard.config(
        text=f"You: {user_score}     |     Computer: {computer_score}"
    )

def reset():
    global user_score, computer_score

    user_score = 0
    computer_score = 0

    scoreboard.config(text="You: 0     |     Computer: 0")
    user_label.config(text="?")
    computer_label.config(text="?")
    result.config(text="Choose your move!", fg="white")

tk.Label(
    root,
    text="ROCK PAPER SCISSORS",
    font=("Segoe UI", 24, "bold"),
    bg="#102A2E",
    fg="white"
).pack(pady=25)

scoreboard = tk.Label(
    root,
    text="You: 0     |     Computer: 0",
    font=("Segoe UI", 16, "bold"),
    bg="#1D4448",
    fg="white",
    width=35,
    pady=12
)
scoreboard.pack()

arena = tk.Frame(root, bg="#102A2E")
arena.pack(pady=25)

for column, title in enumerate(["YOU", "COMPUTER"]):
    tk.Label(
        arena,
        text=title,
        font=("Segoe UI", 13, "bold"),
        bg="#102A2E",
        fg="#99F6E4"
    ).grid(row=0, column=column, padx=55)

user_label = tk.Label(
    arena,
    text="?",
    font=("Segoe UI Emoji", 35),
    bg="#102A2E",
    fg="white",
    width=7
)
user_label.grid(row=1, column=0)

computer_label = tk.Label(
    arena,
    text="?",
    font=("Segoe UI Emoji", 35),
    bg="#102A2E",
    fg="white",
    width=7
)
computer_label.grid(row=1, column=1)

result = tk.Label(
    root,
    text="Choose your move!",
    font=("Segoe UI", 19, "bold"),
    bg="#102A2E",
    fg="white"
)
result.pack(pady=10)

buttons = tk.Frame(root, bg="#102A2E")
buttons.pack(pady=15)

for choice, emoji in choices.items():
    tk.Button(
        buttons,
        text=f"{emoji}\n{choice}",
        font=("Segoe UI Emoji", 16),
        bg="#0D9488",
        fg="white",
        activebackground="#2DD4BF",
        relief="flat",
        cursor="hand2",
        width=9,
        height=2,
        command=lambda c=choice: play(c)
    ).pack(side="left", padx=8)

tk.Button(
    root,
    text="Reset Game",
    font=("Segoe UI", 12),
    bg="#1D4448",
    fg="white",
    relief="flat",
    cursor="hand2",
    command=reset
).pack(pady=10, ipadx=20, ipady=5)

root.mainloop()