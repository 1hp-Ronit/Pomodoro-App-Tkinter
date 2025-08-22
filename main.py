import tkinter as tk

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 0.1
SHORT_BREAK_MIN = 0.1
LONG_BREAK_MIN = 0.1
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    global timer, reps
    screen.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    timer_label.config(text = "Timer")
    tick_label.config(text="")
    reps = 0

# Timer Mechanism
def start_timer():
    global reps
    reps += 1
    work_sec = 60 * WORK_MIN
    short_break_sec = 60 * SHORT_BREAK_MIN
    long_break_sec = 60 * LONG_BREAK_MIN

    if reps % 8 == 0:
        countdown(long_break_sec)
        timer_label.config(text="Long Break", fg=RED)
    elif reps % 2 == 0:
        countdown(short_break_sec)
        timer_label.config(text="Break", fg=PINK)
    else:
        countdown(work_sec)
        timer_label.config(text="Work", fg=GREEN)


# Countdown Mechanism
def countdown(count):
    global timer
    count_min = count // 60
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        timer = screen.after(1000, countdown, count - 1)
    else:
        start_timer()
        tick_label.config(text="✔"*(int(reps//2)), bg=YELLOW, fg="black", font=(FONT_NAME, 12, "bold"))


# UI SETUP

screen = tk.Tk()
screen.title("Pomodoro Timer")
screen.config(padx=100, pady=50, bg=YELLOW)

canvas = tk.Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)

tomato_img = tk.PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=2, row=2)

# ---------------------------- UI ELEMENTS ------------------------------- #
# Timer Label
timer_label = tk.Label(text="Timer", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 50, "bold"))
timer_label.grid(column=2, row=1)

# Start Button
start_button = tk.Button(text="Start", command=start_timer, bg="white", fg="black", font=(FONT_NAME, 12, "bold"))
start_button.grid(column=1, row=3)

# Reset Button
reset_button = tk.Button(text="Reset", command= reset_timer, bg="white", fg="black",
                         font=(FONT_NAME, 12, "bold"))
reset_button.grid(column=3, row=3)

# Tick Label
tick_label = tk.Label(text="", bg=YELLOW, fg="black", font=(FONT_NAME, 12, "bold"))
tick_label.grid(row=4, column=2)
# ---------------------------- END OF CODE ------------------------------- #
screen.mainloop()
