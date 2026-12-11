"""
models/entities/propiedad.py
Entidad Propiedad. Hereda directamente de EntidadBase (no es una persona).
"""
from datetime import date
from decimal import Decimal

from models.entities.entidad_base import EntidadBase
from utils import validaciones as v

TIPOS = ("VIVIENDA", "COMERCIAL", "TERRENO", "INDUSTRIAL")
SUBTIPOS = ("DEPARTAMENTO", "CASA", "LOCAL", "OFICINA")
DISPONIBILIDADES = ("VENTA", "ALQUILER", "AMBAS")


class Propiedad(EntidadBase):
    def __init__(self, tipo, direccion_completa, disponibilidad, precio_solicitado,
                 codigo_propietario, subtipo=None, latitud=None, longitud=None,
                 superficie_terreno=None, superficie_construida=None,
                 anio_construccion=None, habitaciones=None, banos=None,
                 caracteristicas_destacadas=None, estado_conservacion=None,
                 situacion_legal=None, comision_aplicable=None, foto=None,
                 codigo=None, propietario=None):
        super().__init__(codigo)
        self.tipo = tipo
        self.subtipo = subtipo
        self.direccion_completa = direccion_completa
        self.latitud = latitud
        self.longitud = longitud
        self.superficie_terreno = superficie_terreno
        self.superficie_construida = superficie_construida
        self.anio_construccion = anio_construccion
        self.habitaciones = habitaciones
        self.banos = banos
        self.caracteristicas_destacadas = caracteristicas_destacadas
        self.estado_conservacion = estado_conservacion
        self.situacion_legal = situacion_legal
        self.disponibilidad = disponibilidad
        self.precio_solicitado = precio_solicitado
        self.comision_aplicable = comision_aplicable
        self.foto = foto
        self.codigo_propietario = codigo_propietario
        self.__propietario = propietario     # solo lectura (viene de la BD)

    @property
    def tipo(self):
        return self.__tipo

    @tipo.setter
    def tipo(self, valor):
        self.__tipo = v.opcion_valida(valor, "tipo", TIPOS)

    @property
    def subtipo(self):
        return self.__subtipo

    @subtipo.setter
    def subtipo(self, valor):
        self.__subtipo = v.opcion_valida(valor, "subtipo", SUBTIPOS, obligatorio=False)

    @property
    def direccion_completa(self):
        return self.__direccion

    @direccion_completa.setter
    def direccion_completa(self, valor):
        self.__direccion = v.texto_obligatorio(valor, "direccion completa", 300)

    @property
    def latitud(self):
        return self.__latitud

    @latitud.setter
    def latitud(self, valor):
        self.__latitud = v.decimal_en_rango(valor, "latitud", Decimal(-90), Decimal(90))

    @property
    def longitud(self):
        return self.__longitud

    @longitud.setter
    def longitud(self, valor):
        self.__longitud = v.decimal_en_rango(valor, "longitud", Decimal(-180), Decimal(180))

    @property
    def superficie_terreno(self):
        return self.__sup_terreno

    @superficie_terreno.setter
    def superficie_terreno(self, valor):
        self.__sup_terreno = v.decimal_no_negativo(valor, "superficie del terreno")

    @property
    def superficie_construida(self):
        return self.__sup_construida

    @superficie_construida.setter
    def superficie_construida(self, valor):
        self.__sup_construida = v.decimal_no_negativo(valor, "superficie construida")

    @property
    def anio_construccion(self):
        return self.__anio

    @anio_construccion.setter
    def anio_construccion(self, valor):
        self.__anio = v.entero_en_rango(valor, "anio de construccion", 1800, date.today().year + 5)

    @property
    def habitaciones(self):
        return self.__habitaciones

    @habitaciones.setter
    def habitaciones(self, valor):
        self.__habitaciones = v.entero_no_negativo(valor, "habitaciones")

    @property
    def banos(self):
        return self.__banos

    @banos.setter
    def banos(self, valor):
        self.__banos = v.entero_no_negativo(valor, "banos")

    @property
    def caracteristicas_destacadas(self):
        return self.__caracteristicas

    @caracteristicas_destacadas.setter
    def caracteristicas_destacadas(self, valor):
        self.__caracteristicas = v.texto_opcional(valor, "caracteristicas destacadas")

    @property
    def estado_conservacion(self):
        return self.__estado

    @estado_conservacion.setter
    def estado_conservacion(self, valor):
        self.__estado = v.texto_opcional(valor, "estado de conservacion", 100)

    @property
    def situacion_legal(self):
        return self.__situacion_legal

    @situacion_legal.setter
    def situacion_legal(self, valor):
        self.__situacion_legal = v.texto_opcional(valor, "situacion legal", 150)

    @property
    def disponibilidad(self):
        return self.__disponibilidad

    @disponibilidad.setter
    def disponibilidad(self, valor):
        self.__disponibilidad = v.opcion_valida(valor, "disponibilidad", DISPONIBILIDADES)

    @property
    def precio_solicitado(self):
        return self.__precio

    @precio_solicitado.setter
    def precio_solicitado(self, valor):
        self.__precio = v.decimal_positivo(valor, "precio solicitado")

    @property
    def comision_aplicable(self):
        return self.__comision

    @comision_aplicable.setter
    def comision_aplicable(self, valor):
        self.__comision = v.decimal_no_negativo(valor, "comision aplicable")

    @property
    def foto(self):
        return self.__foto

    @foto.setter
    def foto(self, valor):
        self.__foto = v.texto_opcional(valor, "foto (ruta)", 300)

    @property
    def codigo_propietario(self):
        return self.__codigo_propietario

    @codigo_propietario.setter
    def codigo_propietario(self, valor):
        self.__codigo_propietario = v.entero_positivo(valor, "codigo del propietario")

    @property
    def propietario(self):
        return self.__propietario or "-"

    def to_dict(self) -> dict:
        return {
            "codigo": self.codigo,
            "tipo": self.tipo,
            "subtipo": self.subtipo,
            "direccion_completa": self.direccion_completa,
            "latitud": self.latitud,
            "longitud": self.longitud,
            "superficie_terreno": self.superficie_terreno,
            "superficie_construida": self.superficie_construida,
            "anio_construccion": self.anio_construccion,
            "habitaciones": self.habitaciones,
            "banos": self.banos,
            "caracteristicas_destacadas": self.caracteristicas_destacadas,
            "estado_conservacion": self.estado_conservacion,
            "situacion_legal": self.situacion_legal,
            "disponibilidad": self.disponibilidad,
            "precio_solicitado": self.precio_solicitado,
            "comision_aplicable": self.comision_aplicable,
            "foto": self.foto,
            "codigo_propietario": self.codigo_propietario,
            "propietario": self.propietario,
        }

    def __str__(self) -> str:
        tipo = f"{self.tipo}/{self.subtipo}" if self.subtipo else self.tipo
        return (f"[{self.codigo}] {tipo} | {self.direccion_completa} | "
                f"{self.disponibilidad} | Precio: {self.precio_solicitado:,.2f} | "
                f"Propietario: {self.propietario}")

    @classmethod
    def desde_fila(cls, fila: dict):
        return cls(
            tipo=fila["tipo"],
            subtipo=fila["subtipo"],
            direccion_completa=fila["direccion_completa"],
            latitud=fila["latitud"],
            longitud=fila["longitud"],
            superficie_terreno=fila["superficie_terreno"],
            superficie_construida=fila["superficie_construida"],
            anio_construccion=fila["anio_construccion"],
            habitaciones=fila["habitaciones"],
            banos=fila["banos"],
            caracteristicas_destacadas=fila["caracteristicas_destacadas"],
            estado_conservacion=fila["estado_conservacion"],
            situacion_legal=fila["situacion_legal"],
            disponibilidad=fila["disponibilidad"],
            precio_solicitado=fila["precio_solicitado"],
            comision_aplicable=fila["comision_aplicable"],
            foto=fila["foto"],
            codigo_propietario=fila["codigo_propietario"],
            codigo=fila["codigo_propiedad"],
            propietario=fila.get("propietario"),
        )
