"""
views/gui/modulos.py
Vistas concretas. Heredan de BaseView; cada una define sus campos y, si hace
falta, un panel extra (PropiedadView muestra la fotografia con Pillow).
"""
import tkinter as tk
from tkinter import filedialog, ttk

from models.entities.cliente import URGENCIAS
from models.entities.propiedad import DISPONIBILIDADES, SUBTIPOS, TIPOS
from utils.imagenes import EXTENSIONES, cargar_miniatura
from views.gui.base_view import BaseView, CampoVista as C


class ClienteView(BaseView):
    CAMPOS = [
        C("codigo", "Codigo", modo="lectura", en_tabla=True, ancho=60),
        C("nombres", "Nombre completo", requerido=True, en_tabla=True, ancho=170),
        C("telefono", "Telefono", en_tabla=True, ancho=120),
        C("correo", "Correo", en_tabla=True, ancho=190),
        C("presupuesto_aproximado", "Presupuesto", en_tabla=True, ancho=100),
        C("zona_interes", "Zona de interes", en_tabla=True, ancho=150),
        C("tipo_propiedad_buscada", "Tipo buscado", en_tabla=True, ancho=110),
        C("caracteristicas_deseadas", "Caracteristicas deseadas"),
        C("urgencia_busqueda", "Urgencia", "opcion", opciones=URGENCIAS, en_tabla=True, ancho=70),
        C("origen_contacto", "Origen del contacto"),
        C("codigo_empleado", "Agente responsable", "fk"),
        C("agente_responsable", "Agente", modo="tabla", en_tabla=True, ancho=150),
    ]

    def __init__(self, parent):
        super().__init__(parent, self.CAMPOS, "Datos del cliente", columnas_form=3)


class AgenteView(BaseView):
    CAMPOS = [
        C("codigo", "Codigo", modo="lectura", en_tabla=True, ancho=60),
        C("nombres", "Nombres", requerido=True, en_tabla=True, ancho=110),
        C("apellidos", "Apellidos", requerido=True, en_tabla=True, ancho=110),
        C("documento_identidad", "Documento", requerido=True, en_tabla=True, ancho=90),
        C("fecha_nacimiento", "Fecha nacimiento", "fecha"),
        C("direccion", "Direccion"),
        C("telefono", "Telefono", en_tabla=True, ancho=120),
        C("correo", "Correo", en_tabla=True, ancho=190),
        C("licencia_profesional", "Licencia", en_tabla=True, ancho=110),
        C("especializacion", "Especializacion", en_tabla=True, ancho=160),
        C("comision_pactada", "Comision (%)", en_tabla=True, ancho=90),
        C("evaluacion_desempeno", "Evaluacion (0-10)", en_tabla=True, ancho=100),
    ]

    def __init__(self, parent):
        super().__init__(parent, self.CAMPOS, "Datos del agente", columnas_form=3)


class PropiedadView(BaseView):
    """Anade un panel de fotografia (Pillow) a la derecha del formulario."""

    TAM = (300, 220)
    CAMPOS = [
        C("codigo", "Codigo", modo="lectura", en_tabla=True, ancho=60),
        C("tipo", "Tipo", "opcion", True, TIPOS, en_tabla=True, ancho=90),
        C("subtipo", "Subtipo", "opcion", False, SUBTIPOS, en_tabla=True, ancho=110),
        C("direccion_completa", "Direccion", requerido=True, en_tabla=True, ancho=260),
        C("latitud", "Latitud"),
        C("longitud", "Longitud"),
        C("superficie_terreno", "Terreno (m2)"),
        C("superficie_construida", "Construida (m2)", en_tabla=True, ancho=100),
        C("anio_construccion", "Anio construccion"),
        C("habitaciones", "Habitaciones"),
        C("banos", "Banos"),
        C("caracteristicas_destacadas", "Caracteristicas"),
        C("estado_conservacion", "Conservacion"),
        C("situacion_legal", "Situacion legal"),
        C("disponibilidad", "Disponibilidad", "opcion", True, DISPONIBILIDADES, en_tabla=True, ancho=100),
        C("precio_solicitado", "Precio solicitado", requerido=True, en_tabla=True, ancho=100),
        C("comision_aplicable", "Comision aplicable"),
        C("codigo_propietario", "Propietario", "fk", True),
        C("propietario", "Propietario", modo="tabla", en_tabla=True, ancho=170),
        C("foto", "Foto", modo="oculto"),
    ]

    def __init__(self, parent):
        super().__init__(parent, self.CAMPOS, "Datos de la propiedad", columnas_form=2)

    # ------------------------------------------------------------ panel de foto
    def construir_extra(self, padre):
        self._foto_tk = None
        marco = ttk.LabelFrame(padre, text="Fotografia", padding=8)
        marco.pack(side="right", fill="y", padx=(8, 0))

        visor = tk.Frame(marco, width=self.TAM[0], height=self.TAM[1], bg="#e6e6e6",
                         relief="sunken", bd=1)
        visor.pack()
        visor.pack_propagate(False)
        self.lbl_imagen = tk.Label(visor, text="Sin imagen", bg="#e6e6e6", fg="#666",
                                   wraplength=self.TAM[0] - 20)
        self.lbl_imagen.pack(expand=True, fill="both")

        acciones = ttk.Frame(marco)
        acciones.pack(pady=6)
        ttk.Button(acciones, text="Seleccionar imagen…", command=self._elegir).pack(side="left", padx=2)
        ttk.Button(acciones, text="Quitar", command=self._quitar).pack(side="left", padx=2)
        ttk.Label(marco, text="La imagen se conserva al pulsar «Guardar».",
                  foreground="#777", font=("TkDefaultFont", 8)).pack()

    def _elegir(self):
        patron = " ".join(f"*{e}" for e in EXTENSIONES)
        ruta = filedialog.askopenfilename(parent=self, title="Seleccionar imagen",
                                          filetypes=[("Imagenes", patron), ("Todos", "*.*")])
        if ruta:
            self._llamar("agregar_imagen", ruta)

    def _quitar(self):
        if not self.vars["foto"].get():
            self.mostrar_aviso("Esta propiedad no tiene imagen asignada.")
        elif self.confirmar("¿Quitar la imagen de esta propiedad?"):
            self.set_foto("")

    def set_foto(self, ruta_relativa):
        self.vars["foto"].set(ruta_relativa)
        self._mostrar()

    def _mostrar(self):
        ruta = self.vars["foto"].get()
        if not ruta:
            self._foto_tk = None
            self.lbl_imagen.config(image="", text="Sin imagen")
            return
        try:
            self._foto_tk = cargar_miniatura(ruta, self.TAM)
            self.lbl_imagen.config(image=self._foto_tk, text="")
        except OSError:
            self._foto_tk = None
            self.lbl_imagen.config(image="", text=f"Imagen no encontrada:\n{ruta}")

    # ------------------------------------------------------------ sobrescritos
    def llenar_formulario(self, plano):
        super().llenar_formulario(plano)
        self._mostrar()

    def limpiar_formulario(self):
        super().limpiar_formulario()
        self._mostrar()
