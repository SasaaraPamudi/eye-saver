import threading
import tkinter as tk
from PIL import Image
import customtkinter as ctk
import pyttsx3
import random

popup_window = None
interval_ms = 20 * 60 * 1000

CHARACTERS = [
    {
        "name": "Rapunzel",
        "image": "Resources/rapunzel.png",
        "text": "Time to take a break love! Stare at something 20 feet away for 20 seconds.",
        "voice_index": 1
    },
    {
        "name": "Flynn",
        "image": "Resources/flynn.png",
        "text": "Alright, eyes off the screen gorgeous! Stare 20 feet away for 20 seconds.",
        "voice_index": 0
    }
]

def speak_text(text, voice_index=0):
    def _speak():
        try:
            engine = pyttsx3.init()
            engine.setProperty('rate', 195)

            voices = engine.getProperty('voices')
            if voices and voice_index < len(voices):
                engine.setProperty('voice', voices[voice_index].id)
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"Voice engine failed: {e}")

    voice_thread = threading.Thread(target=_speak, daemon=True)
    voice_thread.start()

def check_timer(parent_root):
    selected_character = random.choice(CHARACTERS)
    show_popup(parent_root, selected_character)

def show_popup(parent_root, character_data):
    global popup_window

    if popup_window is not None and popup_window.winfo_exists():
        return

    speak_text(character_data["text"], voice_index=character_data["voice_index"])

    popup_window = ctk.CTkToplevel(parent_root)
    popup_window.title("Look Away Reminder")
    popup_window.attributes("-topmost", True)
    popup_window.overrideredirect(True)
    popup_window.update_idletasks()

    window_width = 500
    window_height = 200
    screen_width = popup_window.winfo_screenwidth()
    screen_height = popup_window.winfo_screenheight()

    x_coordinate = int((screen_width / 2) - (window_width / 2))
    y_coordinate = 20
    popup_window.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

    try:
        pil_image = Image.open(character_data["image"])
        aspect_ratio = pil_image.width / pil_image.height
        target_height = 130
        target_width = int(target_height * aspect_ratio)

        ctk_img = ctk.CTkImage(
            light_image=pil_image,
            dark_image=pil_image,
            size=(target_width, target_height)
        )

        image_label = ctk.CTkLabel(popup_window, image=ctk_img, text="")
        image_label.pack(side="left", padx=15, pady=15)
    except Exception as e:
        print(f"Image load error: {e}")
        placeholder = ctk.CTkLabel(popup_window, text="[Character Art]", width=120, height=120, fg_color="gray")
        placeholder.pack(side="left", padx=15, pady=15)

    content_frame = ctk.CTkFrame(popup_window, fg_color="transparent")
    content_frame.pack(side="right", fill="both", expand=True, padx=15, pady=15)

    dialogue_label = ctk.CTkLabel(content_frame, text=character_data["text"], font=("Arial", 13), wraplength=280,
                                  justify="left")
    dialogue_label.pack(anchor="w", pady=(5, 10))

    countdown_var = tk.StringVar(value="Ready to start...")
    timer_label = ctk.CTkLabel(content_frame, textvariable=countdown_var, font=("Arial", 11, "bold"))
    timer_label.pack(anchor="w", pady=(0, 10))

    seconds_left = 20
    is_running = False

    def countdown():
        nonlocal is_running
        if is_running:
            return
        is_running = True
        button1.configure(state="disabled")
        run_timer()

    def run_timer():
        nonlocal seconds_left
        if seconds_left > 0:
            countdown_var.set(f"Time remaining: {seconds_left}s")

            if seconds_left in [15,10, 5, 3, 2, 1]:
                speak_text(str(seconds_left), voice_index=character_data["voice_index"])
            seconds_left -= 1
            popup_window.after(1000, run_timer)

        else:
            speak_text("Done!", voice_index=character_data["voice_index"])
            countdown_var.set("Time's up")
            popup_window.after(5000, close_popup)

    def close_popup():
        popup_window.destroy()
        parent_root.after(interval_ms, lambda: check_timer(parent_root))

    button1 = ctk.CTkButton(content_frame, text="Start To Look Away", width=170, corner_radius=20, fg_color="green",
                            hover_color="darkgreen", command=countdown)
    button1.pack(pady=2)

    button2 = ctk.CTkButton(content_frame, text="Ignore", width=170, corner_radius=20, fg_color="red",
                            hover_color="darkred", command=close_popup)
    button2.pack(pady=2)


if __name__ == "__main__":
    root = ctk.CTk()
    root.withdraw()
    root.after(interval_ms, lambda: check_timer(root))

    root.mainloop()