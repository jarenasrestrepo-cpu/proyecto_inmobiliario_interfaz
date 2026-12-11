"""
controllers/gui/modulos.py
Controladores concretos de la interfaz: heredan de BaseGuiController y solo
indican como crear una entidad vacia y sus catalogos (listas de llaves foraneas).
"""
from controllers.gui.base_controller import BaseGuiController
from models.entities.agente import Agente
from models.entities.cliente import Cliente
from models.entities.propiedad import Propiedad
from utils.exceptions import ValidacionError
from utils.imagenes import guardar_imagen


class ClienteGuiController(BaseGuiController):
    CATALOGOS = {"codigo_empleado": "listar_agentes_catalogo"}

    def nueva_entidad(self):
        return Cliente(nombres="Temporal")


class AgenteGuiController(BaseGuiController):
    def nueva_entidad(self):
        return Agente(nombres="Temporal", apellidos="Temporal", documento_identidad="0")


class PropiedadGuiController(BaseGuiController):
    CATALOGOS = {"codigo_propietario": "listar_propietarios_catalogo"}

    def __init__(self, modelo, vista):
        super().__init__(modelo, vista)
        vista.vincular(agregar_imagen=self.agregar_imagen)

    def nueva_entidad(self):
        return Propiedad(tipo="VIVIENDA", direccion_completa="Temporal",
                         disponibilidad="VENTA", precio_solicitado=1, codigo_propietario=1)

    def agregar_imagen(self, ruta):
        try:
            ruta_relativa = guardar_imagen(ruta)      # valida con Pillow y copia a imagenes/
        except ValidacionError as error:
            self.vista.mostrar_error("Imagen no valida", [str(error)])
            return
        self.vista.set_foto(ruta_relativa)
