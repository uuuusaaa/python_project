import tkinter as tk
import random
import time

# 題庫
normal_words = ["apple", "banana", "cherry", "grape", "orange"]

hard_words = ["apple pie", "ice cream", "hot dog", "fried rice"]

nightmare_sentences = [
    "I like to study programming",
    "Python is fun to learn",
    "Typing games improve speed",
]

difficulty = "NORMAL"

countdown_job = None
score = 0
start_time = None
rounds_left = 0
total_rounds = 0
time_limit = 10


def number_of_rounds():
    value = entry.get()
    return int(value) if value.isdigit() else 1


def set_difficulty(level):
    global difficulty, time_limit
    difficulty = level

    if level == "NORMAL":
        time_limit = 10
    elif level == "HARD":
        time_limit = 10
    else:
        time_limit = 15

    difficulty_label.config(text=f"Difficulty: {level}")


def get_word():
    if difficulty == "NORMAL":
        return random.choice(normal_words)
    elif difficulty == "HARD":
        return random.choice(hard_words)
    else:
        return random.choice(nightmare_sentences)


def start_game():
    global rounds_left, total_rounds, score, start_time

    rounds_left = number_of_rounds()
    total_rounds = rounds_left
    score = 0
    start_time = time.time()

    message_label.config(text="")
    play_round()


def play_round():
    global current_word, countdown_job

    if countdown_job:
        root.after_cancel(countdown_job)

    if rounds_left <= 0:
        end_game()
        return

    current_word = get_word()

    word_label.config(text=current_word)
    input_entry.delete(0, tk.END)

    countdown(time_limit)


def countdown(n):
    global countdown_job

    if n >= 0:
        count_label.config(text=str(n))
        countdown_job = root.after(1000, lambda: countdown(n - 1))
    else:
        next_round(False)


def check_answer(event=None):
    user_input = input_entry.get().strip()

    if user_input.lower() == current_word.lower():
        message_label.config(text="Correct!", fg="green")
        next_round(True)
    else:
        message_label.config(text="Wrong!", fg="red")


def next_round(correct):
    global rounds_left, score

    if correct:
        score += 1

    rounds_left -= 1

    play_round()


def end_game():
    global start_time

    end_time = time.time()
    elapsed = end_time - start_time
    minutes = elapsed / 60

    wpm = score / minutes if minutes > 0 else 0

    word_label.config(text="Game Over")
    count_label.config(text="--")

    message_label.config(
        text=f"Score: {score}/{total_rounds}\nWPM: {wpm:.2f}", fg="blue"
    )


def typing_feedback(event=None):
    typed = input_entry.get()
    target = current_word[: len(typed)]

    if typed == target:
        input_entry.config(fg="green")
    else:
        input_entry.config(fg="red")


root = tk.Tk()
root.title("Speed Typing Challenge")
root.geometry("360x460")


tk.Label(root, text="Speed Typing Challenge", font=("Arial", 18)).pack(pady=5)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Rounds:").pack(side="left")

entry = tk.Entry(frame, width=5)
entry.pack(side="left", padx=5)


difficulty_label = tk.Label(root, text="Difficulty: NORMAL")
difficulty_label.pack()


button_frame = tk.Frame(root)
button_frame.pack(pady=5)

tk.Button(button_frame, text="NORMAL", command=lambda: set_difficulty("NORMAL")).pack(
    side="left", padx=5
)
tk.Button(button_frame, text="HARD", command=lambda: set_difficulty("HARD")).pack(
    side="left", padx=5
)
tk.Button(
    button_frame, text="NIGHTMARE", command=lambda: set_difficulty("NIGHTMARE")
).pack(side="left", padx=5)


start_button = tk.Button(
    root, text="Start Game", font=("Arial", 14), command=start_game
)
start_button.pack(pady=10)


time_frame = tk.Frame(root)
time_frame.pack()

tk.Label(time_frame, text="Time:", font=("Arial", 16)).pack(side="left")

count_label = tk.Label(time_frame, text="--", font=("Arial", 16))
count_label.pack(side="left")


word_label = tk.Label(root, text="", font=("Arial", 20))
word_label.pack(pady=20)


input_entry = tk.Entry(root, font=("Arial", 16))
input_entry.pack(pady=5)

input_entry.bind("<Return>", check_answer)
input_entry.bind("<KeyRelease>", typing_feedback)


message_label = tk.Label(root, text="", font=("Arial", 14))
message_label.pack(pady=10)


root.mainloop()
