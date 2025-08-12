import tkinter as tk
import time
import math
from tkinter import ttk

root = tk.Tk()
root.title("Mouse Speed Test")
root.geometry("500x400")
root.configure(bg="#f0f0f0")

# Variables
info = tk.StringVar(value="Click 'Start Test' to begin")
time_left = tk.StringVar()
start_time = None
last_x, last_y = None, None
distance = 0
testing = False
remaining_time = 5

def start_test():
    global start_time, distance, last_x, last_y, testing, remaining_time
    distance = 0
    remaining_time = 5
    last_x, last_y = None, None
    start_time = time.time()
    testing = True
    time_left.set("5 seconds remaining")
    info.set("Test in progress - move your mouse!")
    start_btn.config(state=tk.DISABLED)
    countdown()

def countdown():
    global remaining_time, testing
    if testing:
        remaining_time -= 1
        time_left.set(f"{remaining_time} seconds remaining")
        if remaining_time > 0:
            root.after(1000, countdown)
        else:
            end_test()

def track_mouse(event):
    global last_x, last_y, distance
    if not testing:
        return
    if last_x is not None and last_y is not None:
        dx = event.x - last_x
        dy = event.y - last_y
        distance += math.sqrt(dx**2 + dy**2)
    last_x, last_y = event.x, event.y

def end_test():
    global testing
    testing = False
    elapsed = time.time() - start_time
    speed = distance / elapsed if elapsed > 0 else 0
    info.set(f"Test complete!\nDistance: {int(distance)} pixels\nAverage Speed: {int(speed)} pixels/second")
    time_left.set("")
    start_btn.config(state=tk.NORMAL)

# UI Elements
main_frame = tk.Frame(root, bg="#f0f0f0", padx=20, pady=20)
main_frame.pack(expand=True, fill=tk.BOTH)

title_label = tk.Label(main_frame, text="Mouse Speed Test", 
                      font=("Arial", 16, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)

status_frame = tk.Frame(main_frame, bg="#ffffff", bd=1, relief="solid", padx=15, pady=15)
status_frame.pack(pady=10, fill=tk.X)

info_label = tk.Label(status_frame, textvariable=info, 
                     font=("Arial", 12), bg="#ffffff", justify=tk.LEFT)
info_label.pack()

timer_label = tk.Label(status_frame, textvariable=time_left, 
                      font=("Arial", 10, "bold"), bg="#ffffff", fg="#d9534f")
timer_label.pack(pady=5)

start_btn = tk.Button(main_frame, text="Start Test", command=start_test, 
                     font=("Arial", 12), bg="#5bc0de", fg="white",
                     activebackground="#46b8da", bd=0, padx=20, pady=10)
start_btn.pack(pady=20)

instructions = tk.Label(main_frame, 
                       text="Instructions:\n1. Click Start Test\n2. Move mouse continuously for 5 seconds\n3. See your results",
                       font=("Arial", 10), bg="#f0f0f0", justify=tk.LEFT)
instructions.pack()

root.bind("<Motion>", track_mouse)

root.mainloop()
