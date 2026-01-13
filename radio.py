import tkinter as tk
from tkinter import messagebox

def converter():
    try:
        valor = float(entry_valor.get())
        moeda = opcao.get()

        if moeda == "dolar":
            resultado = valor / 5.00
            texto = "Dólar"
        elif moeda == "euro":
            resultado = valor / 5.40
            texto = "Euro"
        elif moeda == "peso":
            resultado = valor / 0.015
            texto = "Peso Argentino"
        else:
            messagebox.showwarning("Aviso", "Selecione uma moeda!")
            return

        label_resultado.config(
            text=f"Valor em {texto}: {resultado}"
        )
    except ValueError:
        messagebox.showerror("Erro", "Digite um valor válido!")

janela = tk.Tk()
janela.title("Conversor de Moedas")
janela.geometry("300x300")

tk.Label(janela, text="Valor em Reais (R$):").pack(pady=10)
entry_valor = tk.Entry(janela)
entry_valor.pack(pady=10)

opcao = tk.StringVar()

tk.Radiobutton(janela, text="Dólar", variable=opcao, value="dolar").pack()
tk.Radiobutton(janela, text="Euro", variable=opcao, value="euro").pack()
tk.Radiobutton(janela, text="Peso Argentino", variable=opcao, value="peso").pack()

tk.Button(janela, text="Converter", command=converter).pack(pady=10)

label_resultado = tk.Label(janela)
label_resultado.pack(pady=10)

janela.mainloop()
