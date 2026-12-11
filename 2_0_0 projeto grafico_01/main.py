
import customtkinter as ctk
import menu
from PIL import Image
SENHA="123"
EMAIL="heros"
def validar_sistema():
   janela.destroy()
   menu.abrir_menu()

def validar_login():
    email_digitado = email.get()
    senha_digitada = senha.get()
    
    if email_digitado == EMAIL and senha_digitada == SENHA:
      status_login.configure(text="Login realizado com sucesso!",text_color="green",font=("comic sans",15,"bold"))
      botao.configure(state="disabled")
      janela.after(500, validar_sistema)
      
    else:
      status_login.configure(text="Email e/ou senha incorretos!",text_color="red",font=("comic sans ",15,"bold"),width=300,height=40, )

ctk.set_appearance_mode("dark")

ctk.set_default_color_theme("blue")

janela=ctk.CTk()

janela.geometry("500x600")

janela.title("Entra Heros")

titulo=ctk.CTkLabel(janela,text="Bem vindo ao sistema",font=("comic sams ",30,"bold"))
titulo.pack(pady=40)

imagem=ctk.CTkImage(dark_image=Image.open("logo.png"),size=(200,130))
visualizar_label=ctk.CTkLabel(janela,image=imagem, text="")
visualizar_label.pack(pady=10)


email=ctk.CTkEntry(janela,placeholder_text="Digite seu email",width=400,height=40,font=("comic sans",20)) 
email.pack(pady=10)


senha=ctk.CTkEntry(janela,placeholder_text="Digite sua senha",width=400,height=40,font=("comic sans",20),show="*")
senha.pack(pady=10)

botao=ctk.CTkButton(janela,text="LOGGAR",width=400,height=40,font=("Roboto",20,"bold"),fg_color="#1E90FF",hover_color="#00FF15",command=validar_login)
botao.pack(pady=10)

status_login=ctk.CTkLabel(janela,text="aqui mostrara o status do login",font=("Arial",10,"bold"))
status_login.pack(pady=10)

janela.mainloop()

