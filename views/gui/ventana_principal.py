"""views/gui/ventana_principal.py - Ventana raiz con Notebook y barra de estado."""
import tkinter as tk
from tkinter import ttk


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Propiedades Ideales - Sistema Inmobiliario")
        self.geometry("1360x880")
        self.minsize(1100, 720)
        estilo = ttk.Style(self)
        if "clam" in estilo.theme_names():
            estilo.theme_use("clam")

        self.barra_estado = ttk.Label(self, text="", anchor="w", relief="sunken", padding=(8, 2))
        self.barra_estado.pack(side="bottom", fill="x")
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=6, pady=6)

    def agregar_pestana(self, vista, titulo):
        self.notebook.add(vista, text=f"  {titulo}  ")

    def set_estado(self, texto):
        self.barra_estado.config(text=texto)
