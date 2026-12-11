"""
utils/exceptions.py
Excepciones propias del proyecto. Permiten distinguir un error de validacion
(dato mal escrito por el usuario) de otros errores, y mostrar mensajes claros.
"""


class AppError(Exception):
    """Clase base de todas las excepciones propias del proyecto."""


class ValidacionError(AppError):
    """Un dato no cumple una regla (obligatorio, longitud, formato, rango...)."""


class ConfiguracionError(AppError):
    """Falta o es incorrecta la configuracion (archivo .env)."""
