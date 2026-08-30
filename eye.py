import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import time
import threading


def show_popup(character_text, image_path="Resources/rapunzel.png"):
    root = tk.Tk()
    root.title("Look Away Reminder")
    root.attributes("-topmost", True)
    root.overrideredirect(True)
    root.update_idletasks()

    window_width = 500
    window_height = 200
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    x_coordinate = int((screen_width / 2) - (window_width / 2))
    y_coordinate = 20
    root.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

    try:
        image = Image.open(image_path)
        resized_image = image.resize((150, 150))
        tk_image = ImageTk.PhotoImage(resized_image)

        image_label = tk.Label(root, image=tk_image)
        image_label.pack(side="left", padx=15, pady=15)
        image_label.image = tk_image
    except Exception:
        placeholder = tk.Label(root, text="[Character Art]", width=15, height=8, bg="lightgray")
        placeholder.pack(side="left", padx=15, pady=15)

    content_frame = tk.Frame(root)
    content_frame.pack(side="right", fill="both", expand=True, padx=15, pady=15)

    dialogue_label = ttk.Label(content_frame, text=character_text, font=("Arial", 11), wraplength=280)
    dialogue_label.pack(anchor="w", pady=(5, 10))

    countdown_var = tk.StringVar(value="Ready to start...")
    timer_label = ttk.Label(content_frame, textvariable=countdown_var, font=("Arial", 10, "bold"))
    timer_label.pack(anchor="w", pady=(0, 10))

    seconds_left = 20
    is_running = False

    def countdown():
        nonlocal is_running
        if is_running:
            return
        is_running = True
        button1.config(state="disabled")
        run_timer()

    def run_timer():
        nonlocal seconds_left
        if seconds_left > 0:
            countdown_var.set(f"Time remaining: {seconds_left}s")
            seconds_left -= 1
            root.after(1000, run_timer)
        else:
            root.destroy()

    button1 = tk.Button(content_frame, text="Start Look Away", width=25, command=countdown)
    button1.pack(fill="x", pady=2)
    button2 = tk.Button(content_frame, text="Ignore", width=25, command=root.destroy)
    button2.pack(fill="x", pady=2)

    root.mainloop()


def timer():
    intervals = 1 * 60

    while True:
        time.sleep(intervals)
        show_popup("Time to take a break love! Stare at something 20 feet away for 20 seconds.")


if __name__ == "__main__":
    background_thread = threading.Thread(target=timer, daemon=True)
    background_thread.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Application stopped.")