#Load a file
import pygame
import time
import tkinter as tk
playlist= [
    {"name": "Jazz", "file":"Jazz.mp3"},
    {"name": "Pop", "file":"Pop.mp3"},
    {"name": "Epic", "file":"Epic.mp3"}
    
]
x=0
def pause_music():
    pygame.mixer.music.pause()
    

def unpause_music():
    pygame.mixer.music.unpause()

def stop_music():
    pygame.mixer.music.stop()

wil = tk.Tk()
wil.title("Welcome to music")
wil.configure(bg="#99bcf1")
wil.geometry("340x560")
album = tk.Label(wil,bg="#99f1bb")
album.pack(pady=(25))
nowplaying=tk.Label
card = tk.Frame(wil, bg="white", relief="groove", bd=2)
card.pack(padx=20, pady=10, fill="x") 
tk.Label(card, text="Musics", bg="#99ncw2").grid(row=1, column=0, sticky="e", padx=8, pady=8)
email_entry = tk.Entry(card, width=22)
email_entry.grid(row=1, column=1, padx=8, pady=8)

def on_click():
    wil.config(text="Button clicked!")


btn = tk.Button(wil, text="Click", command=on_click)
btn.pack()
'''
card = tk.Frame(wil, bg="white", relief="groove", bd=2)
card.pack(padx=20, pady=10, fill="x")


tk.Label(card, text="Name:", bg="white").grid(row=0, column=0, sticky="e", padx=8, pady=8)
name_entry = tk.Entry(card, width=22)
name_entry.grid(row=0, column=1, padx=8, pady=8)

tk.Label(card, text="Email:", bg="white").grid(row=1, column=0, sticky="e", padx=8, pady=8)
email_entry = tk.Entry(card, width=22)
email_entry.grid(row=1, column=1, padx=8, pady=8)

submit = tk.Button(
    wil, text="Press to continue",
    font=("Arial", 12, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white",
    cursor="hand2", padx=20, pady=4,
)
submit.pack(pady=10)
'''
wil.mainloop()
""" pygame.init()
pygame.mixer.init()
pygame.mixer.music.load(playlist("name"))
pygame.mixer.play() """
pygame.init()
pygame.mixer.init()
def musicplay():
    choose=input("Which one of our free songs do you want to play").lower()
#    buttonsay=input("Action- next,pause,preveous")

    for music in playlist:
        if choose.lower() == music["name"].lower():
            pygame.mixer.music.load(music["file"])
            pygame.mixer.music.play()
            print(f'Playing:{music['name']}')
            while pygame.mixer.music.get_busy():
                time.sleep(1)
                pygame.mixer.music.get_volume()

musicplay()
""" def choice():
    musicplay()
    if #user presses a button called stop:
    stop_music() """
    
    


