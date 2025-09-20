import tkinter as tk

# Função para alternar tema
def toggle_theme(event=None):
    global dark_mode
    dark_mode = not dark_mode

    if dark_mode:
        root.config(bg="#121212")
        title.config(bg="#121212", fg="#f5f5f5")
        desc.config(bg="#121212", fg="#f5f5f5")
        canvas.itemconfig(bg_rect, fill="#555")          # fundo switch
        canvas.itemconfig(knob, fill="#ffdd57")         # bolinha amarela
        canvas.coords(knob, 36, 4, 56, 24)              # move bolinha p/ direita
    else:
        root.config(bg="#ffffff")
        title.config(bg="#ffffff", fg="#222")
        desc.config(bg="#ffffff", fg="#222")
        canvas.itemconfig(bg_rect, fill="#ddd")         # fundo claro
        canvas.itemconfig(knob, fill="#fff")            # bolinha branca
        canvas.coords(knob, 4, 4, 24, 24)               # move bolinha p/ esquerda

# Janela principal
root = tk.Tk()
root.title("Theme Toggle Switch")
root.geometry("500x300")
root.resizable(False, False)

dark_mode = False  # estado inicial

# Título
title = tk.Label(root, text="Toggle Dark/Light Mode", font=("Arial", 18))
title.pack(pady=30)

# Texto
desc = tk.Label(root, text="Clique no botão no canto superior direito para alterar o tema.", font=("Arial", 12))
desc.pack()

# Canvas que desenha o switch
canvas = tk.Canvas(root, width=60, height=30, highlightthickness=0, bg=root["bg"])
canvas.place(relx=0.98, rely=0.05, anchor="ne")

# Retângulo arredondado (fundo do switch)
bg_rect = canvas.create_oval(0, 0, 60, 30, fill="#ddd", outline="")

# Bolinha
knob = canvas.create_oval(4, 4, 24, 24, fill="#fff", outline="")

# Evento de clique
canvas.bind("<Button-1>", toggle_theme)

root.mainloop()