"""
models/database.py
CAPA DE ACCESO A DATOS. Es la UNICA clase del proyecto que importa
mysql.connector. Ejecuta procedimientos almacenados y devuelve siempre un
objeto Resultado: o es exitoso (con datos) o trae un mensaje de error.
Nunca deja que una excepcion de MySQL detenga la aplicacion.
"""
from dataclasses import dataclass, field

import mysql.connector
from mysql.connector import Error as ErrorMySQL

from config import obtener_config_bd
from utils.exceptions import ConfiguracionError


@dataclass
class Resultado:
    """Respuesta controlada de cualquier operacion del Modelo."""
    exito: bool
    mensaje: str = ""
    datos: list = field(default_factory=list)
    salidas: tuple = ()          # parametros OUT del procedimiento (ej. codigo nuevo)

    @property
    def primero(self):
        """Primer elemento de 'datos' (o None si esta vacio)."""
        return self.datos[0] if self.datos else None

    @classmethod
    def correcto(cls, datos=None, mensaje="Operacion realizada correctamente.",
                 salidas=()):
        return cls(True, mensaje, datos if datos is not None else [], salidas)

    @classmethod
    def fallido(cls, mensaje: str):
        return cls(False, mensaje)


class Database:
    """Ejecuta procedimientos almacenados con callproc."""

    def ejecutar_sp(self, nombre: str, parametros=()) -> Resultado:
        conexion = None
        try:
            conexion = mysql.connector.connect(**obtener_config_bd())
            cursor = conexion.cursor()   # cursor normal: asi callproc devuelve los valores OUT

            salidas = cursor.callproc(nombre, list(parametros))

            # Convierte cada fila en un diccionario {columna: valor}
            filas = []
            for conjunto in cursor.stored_results():
                columnas = conjunto.column_names
                filas.extend(dict(zip(columnas, fila)) for fila in conjunto.fetchall())

            conexion.commit()
            cursor.close()
            return Resultado.correcto(datos=filas, salidas=tuple(salidas))

        except ConfiguracionError as error:
            return Resultado.fallido(str(error))
        except ErrorMySQL as error:
            if conexion is not None and conexion.is_connected():
                conexion.rollback()
            return Resultado.fallido(self._traducir_error(error, nombre))
        except Exception as error:  # ultimo recurso: la app no debe cerrarse
            return Resultado.fallido(f"Error inesperado: {error}")
        finally:
            if conexion is not None and conexion.is_connected():
                conexion.close()

    @staticmethod
    def _traducir_error(error: ErrorMySQL, procedimiento: str) -> str:
        """Convierte los errores tecnicos de MySQL en mensajes entendibles."""
        codigo = getattr(error, "errno", None)

        if codigo == 1644:            # SIGNAL lanzado por nuestros procedimientos
            return error.msg
        if codigo in (2002, 2003, 2013):
            return ("No se pudo conectar con el servidor MySQL. Verifique que "
                    "este encendido y que los datos del archivo .env sean correctos.")
        if codigo == 1045:
            return "Usuario o contrasena de MySQL incorrectos. Revise el archivo .env."
        if codigo == 1049:
            return ("La base de datos no existe. Ejecute primero los scripts "
                    "de la carpeta sql/ en orden.")
        if codigo == 1305:
            return (f"El procedimiento '{procedimiento}' no existe. Ejecute "
                    "los scripts de la carpeta sql/ en orden.")
        if codigo == 1062:
            return "Ya existe un registro con ese valor, que debe ser unico."
        if codigo in (1451, 1452):
            return "La operacion viola una relacion con otra tabla (llave foranea)."
        if codigo in (1264, 1265, 1292, 1366):
            return "Uno de los datos tiene un valor no permitido por la base de datos."
        return f"Error de base de datos (codigo {codigo})."
