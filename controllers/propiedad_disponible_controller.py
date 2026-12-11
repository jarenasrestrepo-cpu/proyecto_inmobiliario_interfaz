from models.propiedad_disponible_model import PropiedadDisponibleModel
from views.propiedad_disponible_view import PropiedadDisponibleView


class PropiedadDisponibleController:
    def __init__(self, vista):
        self.vista = vista
        self.modelo = PropiedadDisponibleModel()
        self.vista_disponibles = PropiedadDisponibleView()

    def ejecutar(self):
        propiedades = self.modelo.obtener_todas()
        self.vista_disponibles.mostrar_propiedades_disponibles(propiedades)