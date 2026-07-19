from tkinter import *
from tkinter import filedialog
import pygame
import os
from PIL import Image, ImageTk

root = Tk()
root.title('Music Player')
root.geometry("700x300")

pygame.mixer.init()

menubar = Menu(root)
root.config(menu=menubar)

songs = []
current_song = ""
paused = False


def load_music():
    global current_song

    root.directory = filedialog.askdirectory()

    for song in os.listdir(root.directory):
        name, ext = os.path.splitext(song)
        if ext == ".mp3":
            songs.append(song)

    for song in songs:
        song_list.insert("end", song)

    song_list.selection_set(0)
    current_song = songs[song_list.curselection()[0]]


def play_music():
    global current_song, paused

    if not paused:
        pygame.mixer.music.load(os.path.join(root.directory, current_song))
        pygame.mixer.music.play()
    else:
        pygame.mixer.music.unpause()
        paused = False


def pause_music():
    global paused

    pygame.mixer.music.pause()
    paused = True


def next_music():
    try:
        global current_song, paused

        song_list.selection_clear(0, END)
        song_list.selection_set(songs.index(current_song) + 1)
        current_song = songs[song_list.curselection()[0]]
        play_music()

    except:
        pass


def prev_music():
    global current_song, paused

    try:
        song_list.selection_clear(0, END)
        song_list.selection_set(songs.index(current_song) - 1)
        current_song = songs[song_list.curselection()[0]]
        play_music()

    except:
        pass


organise_menu = Menu(menubar, tearoff=False)
organise_menu.add_command(label='select folder', command=load_music)
menubar.add_cascade(label='organise', menu=organise_menu)

song_list = Listbox(root, bg="black", fg="white", width="100", height="15")
song_list.pack()


def load_icon(path):
    img = Image.open(path)
    img = img.resize((40, 40))
    return ImageTk.PhotoImage(img)


play_btn_image = load_icon("pics/462-4623422_youtube-play-button-transparent-png.png")
pause_btn_image = load_icon("pics/81C8Oh-black-pause-button-png-picture.png")
forward_btn_image = load_icon("pics/Media-Controls-Fast-Forward-icon.png")
back_btn_image = load_icon("pics/Media-Controls-Rewind-icon.png")

control_frame = Frame(root)
control_frame.pack()

play_btn = Button(control_frame, image=play_btn_image, borderwidth=0, command=play_music)
pause_btn = Button(control_frame, image=pause_btn_image, borderwidth=0, command=pause_music)
back_btn = Button(control_frame, image=back_btn_image, borderwidth=0, command=prev_music)
forward_btn = Button(control_frame, image=forward_btn_image, borderwidth=0, command=next_music)

play_btn.grid(row=0, column=0, padx=7, pady=10)
pause_btn.grid(row=0, column=1, padx=7, pady=10)
back_btn.grid(row=0, column=2, padx=7, pady=10)
forward_btn.grid(row=0, column=3, padx=7, pady=10)

root.mainloop()