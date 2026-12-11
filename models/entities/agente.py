"""
models/entities/agente.py
Agente HEREDA de Persona: agrega apellidos, documento, licencia, etc.
"""
from decimal import Decimal

from models.entities.persona import Persona
from utils import validaciones as v


class Agente(Persona):
    _MAX_NOMBRES = 100   # en la tabla agente 'nombres' es VARCHAR(100)

    def __init__(self, nombres, apellidos, documento_identidad,
                 fecha_nacimiento=None, direccion=None, telefono=None,
                 correo=None, licencia_profesional=None, especializacion=None,
                 comision_pactada=None, evaluacion_desempeno=None, codigo=None):
        super().__init__(nombres, telefono, correo, codigo)
        self.apellidos = apellidos
        self.documento_identidad = documento_identidad
        self.fecha_nacimiento = fecha_nacimiento
        self.direccion = direccion
        self.licencia_profesional = licencia_profesional
        self.especializacion = especializacion
        self.comision_pactada = comision_pactada
        self.evaluacion_desempeno = evaluacion_desempeno

    @property
    def apellidos(self):
        return self.__apellidos

    @apellidos.setter
    def apellidos(self, valor):
        self.__apellidos = v.texto_obligatorio(valor, "apellidos", 100)

    @property
    def documento_identidad(self):
        return self.__documento

    @documento_identidad.setter
    def documento_identidad(self, valor):
        self.__documento = v.texto_obligatorio(valor, "documento de identidad", 30)

    @property
    def fecha_nacimiento(self):
        return self.__fecha_nacimiento

    @fecha_nacimiento.setter
    def fecha_nacimiento(self, valor):
        self.__fecha_nacimiento = v.fecha_opcional(valor, "fecha de nacimiento")

    @property
    def direccion(self):
        return self.__direccion

    @direccion.setter
    def direccion(self, valor):
        self.__direccion = v.texto_opcional(valor, "direccion", 250)

    @property
    def licencia_profesional(self):
        return self.__licencia

    @licencia_profesional.setter
    def licencia_profesional(self, valor):
        self.__licencia = v.texto_opcional(valor, "licencia profesional", 50)

    @property
    def especializacion(self):
        return self.__especializacion

    @especializacion.setter
    def especializacion(self, valor):
        self.__especializacion = v.texto_opcional(valor, "especializacion", 150)

    @property
    def comision_pactada(self):
        return self.__comision

    @comision_pactada.setter
    def comision_pactada(self, valor):
        self.__comision = v.decimal_en_rango(valor, "comision pactada (%)", Decimal(0), Decimal(100))

    @property
    def evaluacion_desempeno(self):
        return self.__evaluacion

    @evaluacion_desempeno.setter
    def evaluacion_desempeno(self, valor):
        self.__evaluacion = v.decimal_en_rango(valor, "evaluacion de desempeno (0 a 10)", Decimal(0), Decimal(10))

    @property
    def nombre_completo(self) -> str:
        return f"{self.nombres} {self.apellidos}"

    def to_dict(self) -> dict:
        datos = super().to_dict()
        datos.update({
            "apellidos": self.apellidos,
            "documento_identidad": self.documento_identidad,
            "fecha_nacimiento": self.fecha_nacimiento,
            "direccion": self.direccion,
            "licencia_profesional": self.licencia_profesional,
            "especializacion": self.especializacion,
            "comision_pactada": self.comision_pactada,
            "evaluacion_desempeno": self.evaluacion_desempeno,
        })
        return datos

    def __str__(self) -> str:
        return (f"[{self.codigo}] {self.nombre_completo} | Doc: {self.documento_identidad} | "
                f"Especializacion: {self.especializacion or '-'} | "
                f"Evaluacion: {self.evaluacion_desempeno if self.evaluacion_desempeno is not None else '-'}")

    @classmethod
    def desde_fila(cls, fila: dict):
        return cls(
            nombres=fila["nombres"],
            apellidos=fila["apellidos"],
            documento_identidad=fila["documento_identidad"],
            fecha_nacimiento=fila["fecha_nacimiento"],
            direccion=fila["direccion"],
            telefono=fila["telefono"],
            correo=fila["correo"],
            licencia_profesional=fila["licencia_profesional"],
            especializacion=fila["especializacion"],
            comision_pactada=fila["comision_pactada"],
            evaluacion_desempeno=fila["evaluacion_desempeno"],
            codigo=fila["codigo_empleado"],
        )
