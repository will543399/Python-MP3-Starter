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

musicplay()
