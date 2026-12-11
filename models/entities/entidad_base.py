"""
models/entities/entidad_base.py
Clase abstracta de la que heredan TODAS las entidades. Define lo que cada
entidad esta obligada a ofrecer (POLIMORFISMO): __str__, to_dict() y
desde_fila(). El resto de la aplicacion usa estos metodos sin saber si el
objeto es un Cliente, un Agente o una Propiedad.
"""
from abc import ABC, abstractmethod

from utils import validaciones as v


class EntidadBase(ABC):
    def __init__(self, codigo=None):
        self.codigo = codigo

    # ENCAPSULAMIENTO: atributo privado + propiedad que valida
    @property
    def codigo(self):
        return self.__codigo

    @codigo.setter
    def codigo(self, valor):
        self.__codigo = v.entero_positivo(valor, "codigo", obligatorio=False)

    @abstractmethod
    def to_dict(self) -> dict:
        """Datos de la entidad como diccionario."""

    @abstractmethod
    def __str__(self) -> str:
        """Texto legible para mostrar en pantalla."""

    @classmethod
    @abstractmethod
    def desde_fila(cls, fila: dict):
        """Crea la entidad a partir de una fila devuelta por la base de datos."""
