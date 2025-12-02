import tkinter as tk
from tkinter import messagebox
from producer import add_task
from queue_store import taskDeque


class FilaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Fila Assíncrona")

        # Entrada de texto
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=5)

        # Botão adicionar
        self.btn_add = tk.Button(
            root, text="Adicionar Tarefa", command=self.add_task_gui)
        self.btn_add.pack(pady=5)

        # Lista da fila
        self.listbox = tk.Listbox(root, width=50, height=10)
        self.listbox.pack(pady=10)

        # Botão atualizar
        self.btn_refresh = tk.Button(
            root, text="Atualizar Lista", command=self.refresh_list)
        self.btn_refresh.pack(pady=5)

        # Atualização automática a cada 2 segundos
        self.auto_refresh()

    def add_task_gui(self):
        task = self.entry.get().strip()

        if not task:
            messagebox.showwarning("Aviso", "Digite um nome para a tarefa!")
            return

        add_task(task)
        self.entry.delete(0, tk.END)
        self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for item in taskDeque:
            self.listbox.insert(tk.END, item)
        messagebox.showwarning("LISTA ATUALIZADA COM SUCESSO!")

    def auto_refresh(self):
        self.refresh_list()
        self.root.after(2000, self.auto_refresh)
