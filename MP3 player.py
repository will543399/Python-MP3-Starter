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

def play_music(file, name):
    pygame.mixer.music.load(file)
    pygame.mixer.music.play()
    nowplaying.config(text=f"Now Playing: {name}")

def pause_music():
    pygame.mixer.music.pause()

def unpause_music():
    pygame.mixer.music.unpause()

def stop_music():
    pygame.mixer.music.stop()
    nowplaying.config(text="Stopped")

wil = tk.Tk()
wil.title("Welcome to music")
wil.configure(bg="#99bcf1")
wil.geometry("340x560")
album = tk.Label(wil,bg="#99f1bb",text="Music choice")
album.pack(pady=(25))
nowplaying = tk.Label(wil, text="Now Playing: None", bg="#99bcf1", font=("Arial", 14))
nowplaying.pack(pady=10)
nowplaying=tk.Label
card = tk.Frame(wil, bg="white", relief="groove", bd=2)
card.pack(padx=20, pady=10, fill="x") 


def on_click():
    wil.config(text="Button clicked!")


btn = tk.Button(wil, text="Jazz", command=on_click)
btn.pack(side="right",ipady=20 ,ipadx=30,expand=True,padx=8, anchor="s")
btn = tk.Button(wil, text="Pop", command=on_click)
btn.pack(side="right",ipady=20, ipadx=30, expand=True,padx=7, anchor="s")
btn = tk.Button(wil, text="Epic", command=on_click)
btn.pack(side="right", ipady=20, ipadx=30,expand=True,padx=6, anchor="s")

wil.mainloop()

pygame.init()
pygame.mixer.init()
'''
def musicplay(file, name, image):
    pygame.mixer.music.load(file)
    pygame.mixer.music.play()
    print(f"Playing: {name}")
'''
#    buttonsay=input("Action- next,pause,preveous")
play = tk.Label(
    wil,
    text="Which one of our free songs do you want to play?",
    bg="#223147",
    fg="white",
    font=("Arial", 20, "bold")
)
nowplaying.pack(pady=18, anchor="center")
choose=input("Which one of our free songs do you want to play").lower()
for music in playlist:

    if choose.lower() == music["name"].lower():
        pygame.mixer.music.load(music["file"])
        pygame.mixer.music.play()
        print(f"Playing:{music['name']}")
        while pygame.mixer.music.get_busy():
            time.sleep(1)
            pygame.mixer.music.get_volume()



for music in playlist:
    tk.Button(
        wil,
        text=music["name"],
        width=26,
        bg="#99f1bb",
        fg="black",
        relief="groove",
        font=('Arial',31, 'bold'),
        command=lambda m=music: play_music(playlist["file"], playlist["name"])
    ).pack(padx=10, pady=10)

""" tk.Button(controls, text="Pause", width=10, command=pause_music).grid(row=0, column=0, padx=5)
tk.Button(controls, text="Unpause", width=10, command=unpause_music).grid(row=0, column=1, padx=5)
tk.Button(controls, text="Stop", width=10, command=stop_music).grid(row=0, column=2, padx=5) 

musicplay()
def choice():
    musicplay()
    if #user presses a button called stop:
    stop_music() """
    
    


