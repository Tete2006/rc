import tkinter as tk

def adicionar_itens():
    lista.clear()
    for item, var in itens.items():
        if var.get() == 1:
            lista[item] = "Selecionado"

    label_resultado.config(text=lista)

janela = tk.Tk()
janela.title("Lista de Supermercado")
janela.geometry("350x300")

itens = {
    "Arroz": tk.IntVar(),
    "Feijão": tk.IntVar(),
    "Leite": tk.IntVar(),
    "Carne": tk.IntVar(),
    "Pão": tk.IntVar()
}

lista = {}

tk.Label(janela, text="Selecione os itens:").pack(padx=10)

for item, var in itens.items():
    tk.Checkbutton(janela, text=item, variable=var).pack(pady=10)

tk.Button(janela, text="Adicionar à lista", command=adicionar_itens).pack(pady=10)

label_resultado = tk.Label(janela)
label_resultado.pack(pady=10)

janela.mainloop()

