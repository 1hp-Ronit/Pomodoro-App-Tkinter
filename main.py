import tkinter as tk
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

# ---------------------------- TIMER RESET ------------------------------- # 




# ---------------------------- TIMER MECHANISM ------------------------------- # 

# Countdown Mechanism
def countdown(count):
    canvas.itemconfig(timer_text, text = count)
    if count > 0:
        screen.after(1000, countdown, count - 1)
    




#UI SETUP 

screen = tk.Tk()
screen.title("Pomodoro Timer")
screen.config(padx = 100, pady = 50, bg = YELLOW)




canvas = tk.Canvas(width = 200, height=224, bg=YELLOW, highlightthickness=0)

tomato_img = tk.PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text = "00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=2, row = 2)
countdown(5)  # Start countdown from 5 seconds for testing



# ---------------------------- UI ELEMENTS ------------------------------- #
#Timer Label 
timer_label = tk.Label(text  = "Timer", fg =GREEN, bg = YELLOW, font = (FONT_NAME, 50, "bold"))
timer_label.grid(column = 2, row = 1)

# Start Button
start_button = tk.Button(text= "Start", command=lambda: print("Start Timer"), bg="white", fg="black", font=(FONT_NAME, 12, "bold"))
start_button.grid(column=1, row=3)

# Reset Button
reset_button = tk.Button(text = "Reset", command= lambda: print("Reset Timer"), bg= "white", fg = "black", font=(FONT_NAME, 12, "bold"))
reset_button.grid(column =3 , row = 3)

#Tick Label
tick_label = tk.Label(text = "✔", bg=YELLOW, fg="black", font=(FONT_NAME, 12, "bold"))
tick_label.grid(row=4, column=2)
# ---------------------------- END OF CODE ------------------------------- #
screen.mainloop()