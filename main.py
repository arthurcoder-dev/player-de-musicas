import pygame as pg, customtkinter as ctk
from PIL import Image
from tkinter import filedialog as fd

janela = ctk.CTk()
janela.title("Player de Músicas")
janela.geometry("300x400")

titulo = ctk.CTkLabel(janela, text="Meu Player de Músicas", font=("Arial", 20))
titulo.pack()

frame_musica = ctk.CTkFrame(janela)
frame_musica.place(relx=0.5, rely=0.5, anchor="center")

musicas = [
    "musics/musica.mp3",
    "musics/musica2.mp3",
    "musics/musica3.mp3"
]

capas = [
    "assets/capa.png",
    "assets/capa2.png",
    "assets/capa3.png"
]

nomes = [
    "Come As You Are",
    "Naquela Mesa",
    "Till I Collapse"
]

autores = [
    "Nirvana",
    "Nelson Gonçalves",
    "Eminem"
]

musica_tocando = 1
musica_atual = 0

capa = Image.open(capas[musica_atual])
capa_ctk = ctk.CTkImage(light_image=capa, dark_image=capa, size=(150, 150))

capa_display = ctk.CTkLabel(frame_musica, image=capa_ctk, text="")
capa_display.pack()

nome_musica = ctk.CTkLabel(frame_musica, text=nomes[musica_atual], font=("Arial", 18))
nome_musica.pack()

nome_autor = ctk.CTkLabel(frame_musica, text=autores[musica_atual], font=("Arial", 14))
nome_autor.pack()

frame_controles = ctk.CTkFrame(janela)
frame_controles.place(relx=0.5, rely=0.85, anchor="center")

pg.mixer.init()
pg.mixer.music.load(musicas[musica_atual])
pg.mixer.music.play()

def tocar():
    global musica_tocando

    if musica_tocando == 0:
        pg.mixer.music.unpause()
        botao_play.configure(text="⏸")
        musica_tocando = 1

    elif musica_tocando == 1:
        pg.mixer.music.pause()
        botao_play.configure(text="▶")
        musica_tocando = 0

def avancar():
    global musica_atual, capa

    if musica_atual < 2:
        musica_atual = musica_atual + 1
    elif musica_atual == 2:
        musica_atual = 0

    pg.mixer.music.load(musicas[musica_atual])
    pg.mixer.music.play()

    capa = Image.open(capas[musica_atual])
    capa_ctk = ctk.CTkImage(light_image=capa, dark_image=capa, size=(150, 150))
    capa_display.configure(image=capa_ctk)
    nome_musica.configure(text=nomes[musica_atual])
    nome_autor.configure(text=autores[musica_atual])

def voltar():
    global musica_atual, capa

    if musica_atual > 0:
        musica_atual = musica_atual - 1
    elif musica_atual == 0:
        musica_atual = 2

    pg.mixer.music.load(musicas[musica_atual])
    pg.mixer.music.play()

    capa = Image.open(capas[musica_atual])
    capa_ctk = ctk.CTkImage(light_image=capa, dark_image=capa, size=(150, 150))
    capa_display.configure(image=capa_ctk)
    nome_musica.configure(text=nomes[musica_atual])
    nome_autor.configure(text=autores[musica_atual])

def verificar_musica():
    musica_acabou = not pg.mixer.music.get_busy()

    if musica_acabou == True and musica_tocando == 1:
        avancar()

    janela.after(100, verificar_musica)


botao_voltar = ctk.CTkButton(

    frame_controles,
    text="⏮",
    font=("Arial", 15),
    width=30,
    height=30,
    command=voltar

    )
botao_voltar.pack(side="left", padx=10)

botao_play = ctk.CTkButton(

    frame_controles,
    text="⏸",
    font=("Arial", 20),
    width=40,
    height=40,
    command=tocar
    
    )
botao_play.pack(side="left", padx=10)

botao_avancar = ctk.CTkButton(

    frame_controles,
    text="⏭",
    font=("Arial", 15),
    width=30,
    height=30,
    command=avancar

    )
botao_avancar.pack(side="left", padx=10)

verificar_musica()

janela.mainloop()