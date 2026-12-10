#Load a file
import pygame
playlist= {
    
}
def load():
    pygame.mixer.music.load(playlist[0])
load(filename) 
load(fileobj, namehint="") 
play(loops=0, start=0.0, fade_ms=0)
#play a file
#number play
#show a pic

#_add all under mp3 dictionary and figure that out 

""" import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

tk.Label(window, text="Beat it by Michael Jackson", bg="lightblue").pack(fill="x")
tk.Label(window, text="middle", bg="Black").pack(fill="both", expand=True)
tk.Label(window, text="bottom", bg="lightblue").pack(fill="x")
label = tk.Label(
    window,
    text="Welcome! Listen, X if you want to sign up",
    font=("Arial", 12, "bold"),
    fg="White",          # text color
    bg="#2b6cb0",        # background color
    padx=0, pady=10,    # space inside the label
)
label.pack(pady=10)

window.mainloop()
import tkinter as tk

window = tk.Tk()
window.title("Sign Up")
window.configure(bg="#e8eef7")
window.geometry("320x260")

# --- pack() is used for the window's own widgets ---
title = tk.Label(
    window, text="Join the Club",
    font=("Arial", 18, "bold"), fg="#1a365d", bg="#e8eef7",
)
title.pack(pady=(15, 5))

card = tk.Frame(window, bg="white", relief="groove", bd=2)
card.pack(padx=20, pady=10, fill="x")

submit = tk.Button(
    window, text="Submit",
    font=("Arial", 12, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#004594", activeforeground="green",
    cursor="hand2", padx=20, pady=4,
)
submit.pack(pady=10)

window.mainloop() """