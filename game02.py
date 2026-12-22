
import tkinter as tk
import random

# Game Logic
secret = random.randint(1, 100)
attempts = 0
max_attempts = 3

# Main Window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("500x550")
root.configure(bg="#15152b")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="NUMBER GUESSING",
    font=("Arial", 24, "bold"),
    fg="#00ffff",
    bg="#15152b"
)
title.pack(pady=30)

# Subtitle
subtitle = tk.Label(
    root,
    text="Guess a number between 1 and 100",
    font=("Arial", 12),
    fg="white",
    bg="#15152b"
)
subtitle.pack(pady=10)

# Input Box
entry = tk.Entry(
    root,
    font=("Arial", 20),
    justify="center",
    width=12,
    bg="#252545",
    fg="white",
    insertbackground="white"
)
entry.pack(pady=20)

# Result Message
result = tk.Label(
    root,
    text="Enter your first guess!",
    font=("Arial", 14, "bold"),
    fg="#00ffff",
    bg="#15152b"
)
result.pack(pady=15)

# Attempts Label
attempt_label = tk.Label(
    root,
    text="Attempts: 0 / 7",
    font=("Arial", 14),
    fg="white",
    bg="#15152b"
)
attempt_label.pack(pady=10)


# Guess Function
def check_guess():
    global attempts

    if attempts >= max_attempts:
        return

    try:
        guess = int(entry.get())
    except ValueError:
        result.config(text="Please enter a valid number!")
        return

    if guess < 1 or guess > 100:
        result.config(text="Enter a number from 1 to 100!")
        return

    attempts += 1
    attempt_label.config(
        text=f"Attempts: {attempts} / {max_attempts}"
    )

    if guess < secret:
        result.config(text="Too Low! Try Again!", fg="red")

    elif guess > secret:
        result.config(text="Too High! Try Again!", fg="red")

    else:
        result.config(text="Congratulations! You Won!", fg="#00ff88")
        guess_button.config(state="disabled")
        return

    if attempts == max_attempts:
        result.config(text=f"Game Over! Number was {secret}", fg="red")
        guess_button.config(state="disabled")

    entry.delete(0, tk.END)


# Guess Button
guess_button = tk.Button(
    root,
    text="GUESS NOW",
    font=("Arial", 14, "bold"),
    bg="#7c4dff",
    fg="white",
    width=15,
    command=check_guess
)
guess_button.pack(pady=20)


# Restart Function
def restart_game():
    global secret, attempts

    secret = random.randint(1, 100)
    attempts = 0

    entry.delete(0, tk.END)
    result.config(text="Enter your first guess!", fg="#00ffff")
    attempt_label.config(text="Attempts: 0 / 7")
    guess_button.config(state="normal")


# Restart Button
restart_button = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 12, "bold"),
    bg="#252545",
    fg="white",
    command=restart_game
)
restart_button.pack(pady=10)

# Run Application
root.mainloop()
