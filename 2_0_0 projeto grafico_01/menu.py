import customtkinter as ctk
import tela
import cota
from PIL import Image
def ir_para_cota(janela):
    janela.withdraw()
    cota.abrir_cotacao(janela)

def ir_para_calculadora(janela):
    janela.withdraw()
    tela.abrir_calc(janela)

def abrir_menu():
    ctk.set_appearance_mode("dark")

    ctk.set_default_color_theme("blue")

    janela=ctk.CTk()

    janela.geometry("500x600")

    janela.title("menu pricipal ")

    titulo=ctk.CTkLabel(janela,text=" menu principal ",font=("comic sans ",30,"bold"))
    titulo.pack(pady=40)

    imagem=ctk.CTkImage(dark_image=Image.open("logo.png"),size=(200,130))
    visualizar_label=ctk.CTkLabel(janela,image=imagem, text="")
    visualizar_label.pack(pady=10)

    botao1=ctk.CTkButton(janela,text="cota-frete",width=400,height=40,font=("Roboto",20,"bold"),fg_color="#154708",hover_color="#4C00FF",command=lambda: ir_para_cota(janela))
    botao1.pack(pady=10)

    botao2=ctk.CTkButton(janela,text="calculadora ",width=400,height=40,font=("Roboto",20,"bold"),fg_color="#00B30F",hover_color="#0400FF",command=lambda: ir_para_calculadora(janela))
    botao2.pack(pady=10)

    botao3=ctk.CTkButton(janela,text="sair ",width=400,height=40,font=("Roboto",20,"bold"),fg_color="#FF0040",hover_color="#2600ff",command=lambda: janela.destroy())
    botao3.pack(pady=10)
    

    janela.mainloop()
