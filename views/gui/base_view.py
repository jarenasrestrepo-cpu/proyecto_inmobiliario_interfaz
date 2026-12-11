"""
views/gui/base_view.py
VISTA BASE de la interfaz grafica (HERENCIA): tabla + formulario + botones,
construidos a partir de una lista de CampoVista. Las vistas concretas heredan de
esta clase y solo definen sus campos y lo particular de cada modulo.

La vista NO conoce al modelo: expone callbacks (vincular) que conecta el controlador.
"""
import tkinter as tk
from dataclasses import dataclass
from tkinter import ttk, messagebox


@dataclass
class CampoVista:
    nombre: str                  # nombre del atributo de la entidad
    etiqueta: str
    tipo: str = "texto"          # texto | fecha | opcion | fk
    requerido: bool = False
    opciones: tuple = ()
    modo: str = "normal"         # normal | lectura | tabla | oculto
    en_tabla: bool = False
    ancho: int = 110


class BaseView(ttk.Frame):
    def __init__(self, parent, campos, titulo="Datos", columnas_form=3):
        super().__init__(parent, padding=8)
        self.campos = campos
        self.titulo = titulo
        self.columnas_form = columnas_form
        self.columnas = [c for c in campos if c.en_tabla]
        self.vars = {c.nombre: tk.StringVar() for c in campos}
        self.widgets, self.callbacks, self.cambios = {}, {}, {}
        self._job_busqueda = None
        self._silencio = False

        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self._construir_busqueda()
        self._construir_tabla()
        self._construir_zona_inferior()

    # ------------------------------------------------------------ construccion
    def _construir_busqueda(self):
        barra = ttk.Frame(self)
        barra.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        ttk.Label(barra, text="Buscar:").pack(side="left")
        self.var_busqueda = tk.StringVar()
        entrada = ttk.Entry(barra, textvariable=self.var_busqueda, width=40)
        entrada.pack(side="left", padx=6)
        entrada.bind("<KeyRelease>", self._on_tecla_busqueda)
        ttk.Button(barra, text="Limpiar", command=self._limpiar_busqueda).pack(side="left")
        self.lbl_total = ttk.Label(barra, text="")
        self.lbl_total.pack(side="right")

    def _on_tecla_busqueda(self, _evento):
        """Espera 400 ms sin teclear antes de consultar (evita una consulta por letra)."""
        if self._job_busqueda:
            self.after_cancel(self._job_busqueda)
        self._job_busqueda = self.after(400, lambda: self._llamar("buscar", self.var_busqueda.get()))

    def _limpiar_busqueda(self):
        self.var_busqueda.set("")
        self._llamar("buscar", "")

    def _construir_tabla(self):
        marco = ttk.Frame(self)
        marco.grid(row=1, column=0, sticky="nsew")
        self.tabla = ttk.Treeview(marco, columns=[c.nombre for c in self.columnas],
                                  show="headings", selectmode="browse", height=6)
        for c in self.columnas:
            self.tabla.heading(c.nombre, text=c.etiqueta,
                               command=lambda n=c.nombre: self._ordenar(n, False))
            self.tabla.column(c.nombre, width=c.ancho, anchor="w")
        sy = ttk.Scrollbar(marco, orient="vertical", command=self.tabla.yview)
        sx = ttk.Scrollbar(marco, orient="horizontal", command=self.tabla.xview)
        self.tabla.configure(yscrollcommand=sy.set, xscrollcommand=sx.set)
        sy.pack(side="right", fill="y")
        sx.pack(side="bottom", fill="x")
        self.tabla.pack(side="left", fill="both", expand=True)
        self.tabla.bind("<<TreeviewSelect>>", self._on_select)

    def _construir_zona_inferior(self):
        zona = ttk.Frame(self)
        zona.grid(row=2, column=0, sticky="ew", pady=(8, 0))
        self.formulario = ttk.LabelFrame(zona, text=self.titulo, padding=8)
        self.formulario.pack(side="left", fill="both", expand=True)
        self._construir_formulario()
        self.construir_extra(zona)                      # gancho para las subclases

        botones = ttk.Frame(self)
        botones.grid(row=3, column=0, sticky="ew", pady=(8, 0))
        ttk.Button(botones, text="Nuevo", command=lambda: self._llamar("nuevo")).pack(side="left")
        ttk.Button(botones, text="Guardar", command=lambda: self._llamar("guardar")).pack(side="left", padx=6)
        ttk.Button(botones, text="Eliminar", command=lambda: self._llamar("eliminar")).pack(side="left")
        ttk.Button(botones, text="Actualizar lista", command=lambda: self._llamar("refrescar")).pack(side="left", padx=6)
        self.lbl_estado = ttk.Label(botones, text="Modo: nuevo registro", foreground="#555")
        self.lbl_estado.pack(side="right")

    def construir_extra(self, padre):
        """Las subclases pueden anadir paneles a la derecha del formulario."""

    def _construir_formulario(self):
        n = self.columnas_form
        visibles = [c for c in self.campos if c.modo in ("normal", "lectura")]
        for i, c in enumerate(visibles):
            fila, col = divmod(i, n)
            texto = c.etiqueta
            if c.tipo == "fecha":
                texto += " (AAAA-MM-DD)"
            if c.requerido and c.modo == "normal":
                texto += " *"
            ttk.Label(self.formulario, text=texto).grid(row=fila, column=col * 2, sticky="e",
                                                        padx=(8, 4), pady=3)
            var = self.vars[c.nombre]
            if c.tipo in ("opcion", "fk"):
                w = ttk.Combobox(self.formulario, textvariable=var, state="readonly", width=24,
                                 values=([] if c.requerido else [""]) + list(c.opciones))
                w.bind("<<ComboboxSelected>>", lambda e, nom=c.nombre: self._cambio(nom))
            else:
                w = ttk.Entry(self.formulario, textvariable=var, width=26)
                if c.modo == "lectura":
                    w.configure(state="readonly")
            w.grid(row=fila, column=col * 2 + 1, sticky="ew", padx=(0, 8), pady=3)
            self.widgets[c.nombre] = w
        for k in range(n):
            self.formulario.columnconfigure(k * 2 + 1, weight=1)

    # ------------------------------------------------------------ eventos
    def vincular(self, **callbacks):
        self.callbacks.update(callbacks)

    def al_cambiar(self, nombre_campo, callback):
        self.cambios[nombre_campo] = callback

    def _llamar(self, nombre, *args):
        cb = self.callbacks.get(nombre)
        if cb:
            cb(*args)

    def _cambio(self, nombre):
        cb = self.cambios.get(nombre)
        if cb:
            cb()

    def _on_select(self, _evento):
        if self._silencio:
            return
        sel = self.tabla.selection()
        if sel:
            self._llamar("seleccionar", sel[0])

    def _ordenar(self, columna, descendente):
        def clave(par):
            try:
                return (0, float(par[0].replace(",", "")), "")
            except ValueError:
                return (1, 0, par[0].lower())
        items = [(self.tabla.set(i, columna), i) for i in self.tabla.get_children("")]
        items.sort(key=clave, reverse=descendente)
        for pos, (_, iid) in enumerate(items):
            self.tabla.move(iid, "", pos)
        self.tabla.heading(columna, command=lambda: self._ordenar(columna, not descendente))

    # ------------------------------------------------------------ API para el controlador
    def cargar_tabla(self, filas):
        self.tabla.delete(*self.tabla.get_children())
        for iid, valores in filas:
            self.tabla.insert("", "end", iid=iid, values=valores)
        self.lbl_total.config(text=f"{len(filas)} registro(s)")

    def obtener_formulario(self):
        return {n: v.get() for n, v in self.vars.items()}

    def llenar_formulario(self, plano):
        for n, v in self.vars.items():
            v.set(plano.get(n, ""))

    def limpiar_formulario(self):
        for v in self.vars.values():
            v.set("")

    def valor(self, nombre):
        return self.vars[nombre].get()

    def set_opciones(self, nombre, lista):
        c = next(c for c in self.campos if c.nombre == nombre)
        self.widgets[nombre].configure(values=([] if c.requerido else [""]) + list(lista))

    def habilitar(self, nombre, si):
        w = self.widgets[nombre]
        if isinstance(w, ttk.Combobox):
            w.configure(state="readonly" if si else "disabled")
        else:
            w.configure(state="normal" if si else "disabled")

    def deseleccionar(self):
        self._silencio = True
        self.tabla.selection_remove(self.tabla.selection())
        self._silencio = False

    def seleccionar_fila(self, iid, notificar=True):
        if self.tabla.exists(iid):
            self._silencio = not notificar
            self.tabla.selection_set(iid)
            self.tabla.see(iid)
            self._silencio = False

    def set_estado(self, texto):
        self.lbl_estado.config(text=texto)

    # ------------------------------------------------------------ mensajes
    def mostrar_error(self, titulo, mensajes):
        messagebox.showerror(titulo, "\n".join(f"• {m}" for m in mensajes), parent=self)

    def mostrar_info(self, texto):
        messagebox.showinfo("Informacion", texto, parent=self)

    def mostrar_aviso(self, texto):
        messagebox.showwarning("Atencion", texto, parent=self)

    def confirmar(self, texto):
        return messagebox.askyesno("Confirmar", texto, parent=self)
