"""
models/entities/persona.py
Clase PADRE de la jerarquia del dominio: Persona -> Cliente / Agente.
Reune lo que tienen en comun las personas: nombres, telefono y correo.
"""
from models.entities.entidad_base import EntidadBase
from utils import validaciones as v


class Persona(EntidadBase):
    _MAX_NOMBRES = 150   # los hijos pueden cambiarlo segun su tabla

    def __init__(self, nombres, telefono=None, correo=None, codigo=None):
        super().__init__(codigo)
        self.nombres = nombres
        self.telefono = telefono
        self.correo = correo

    @property
    def nombres(self):
        return self.__nombres

    @nombres.setter
    def nombres(self, valor):
        self.__nombres = v.texto_obligatorio(valor, "nombres", self._MAX_NOMBRES)

    @property
    def telefono(self):
        return self.__telefono

    @telefono.setter
    def telefono(self, valor):
        self.__telefono = v.telefono_opcional(valor)

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        self.__correo = v.correo_opcional(valor)

    def to_dict(self) -> dict:
        return {
            "codigo": self.codigo,
            "nombres": self.nombres,
            "telefono": self.telefono,
            "correo": self.correo,
        }
