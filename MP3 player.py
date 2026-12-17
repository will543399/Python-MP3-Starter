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
album = tk.Label(wil,bg="#99f1bb",text="Music choice")
album.pack(pady=(25))
nowplaying=tk.Label
card = tk.Frame(wil, bg="white", relief="groove", bd=2)
card.pack(padx=20, pady=10, fill="x") 
tk.Label(card, text="Music:", bg="Purple",font=('Arial',31,'bold')).grid(row=0, column=40, sticky="w", padx=20, pady=8)
tk.Label(card, text="Jazz", bg="Purple",font=('Arial',21,'bold')).grid(row=240, column=40, sticky="e", padx=8, pady=8)
tk.Label(card, text="Pop", bg="Purple",font=('Arial',21,'bold')).grid(row=80, column=40, sticky="e", padx=8, pady=8)
tk.Label(card, text="Epic", bg="Purple",font=('Arial',21,'bold')).grid(row=160, column=40, sticky="e", padx=8, pady=8)

def on_click():
    wil.config(text="Button clicked!")


btn = tk.Button(wil, text="Click", command=on_click)
btn.pack(side="left", padx=8)
btn = tk.Button(wil, text="Click", command=on_click)
btn.pack(side="top", padx=8)
btn = tk.Button(wil, text="Click", command=on_click)
btn.pack(side="bottom", padx=8)

wil.mainloop()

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
for music in playlist:
    tk.Button(
        wil,
        text=music["song_name"],
        width=26,
        bg="#99f1bb",
        fg="black",
        relief="groove",
        font=('Arial',11,'bold'),
        command=lambda f=music['music_file'],n=music['music_name'],i=music['image_file']:musicplay(f,n,i)
        ).pack(side=" ",padx=10,pady=10)




musicplay()
""" def choice():
    musicplay()
    if #user presses a button called stop:
    stop_music() """
    
    


