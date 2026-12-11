"""
utils/validaciones.py
Funciones reutilizables para validar datos. Cada una devuelve el dato ya
limpio y convertido (texto sin espacios sobrantes, int, Decimal, date...)
o lanza ValidacionError con un mensaje claro en espanol.
"""
import re
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from utils.exceptions import ValidacionError

PATRON_CORREO = re.compile(r"^[\w.+\-]+@[\w\-]+(\.[\w\-]+)+$")
PATRON_TELEFONO = re.compile(r"^[0-9+\-\s()]{6,30}$")


def _vacio(valor) -> bool:
    return valor is None or (isinstance(valor, str) and valor.strip() == "")


# ------------------------------- TEXTO -------------------------------------
def texto_obligatorio(valor, campo: str, max_len: int | None = None) -> str:
    if _vacio(valor):
        raise ValidacionError(f"El campo '{campo}' es obligatorio.")
    texto = str(valor).strip()
    if max_len and len(texto) > max_len:
        raise ValidacionError(
            f"El campo '{campo}' no puede superar {max_len} caracteres.")
    return texto


def texto_opcional(valor, campo: str, max_len: int | None = None):
    if _vacio(valor):
        return None
    return texto_obligatorio(valor, campo, max_len)


def correo_opcional(valor, campo: str = "correo"):
    if _vacio(valor):
        return None
    correo = texto_obligatorio(valor, campo, 150)
    if not PATRON_CORREO.match(correo):
        raise ValidacionError(
            f"El campo '{campo}' no tiene un formato de correo valido "
            "(ejemplo: nombre@dominio.com).")
    return correo


def telefono_opcional(valor, campo: str = "telefono"):
    if _vacio(valor):
        return None
    telefono = texto_obligatorio(valor, campo, 30)
    if not PATRON_TELEFONO.match(telefono):
        raise ValidacionError(
            f"El campo '{campo}' solo admite numeros, espacios, +, - y "
            "parentesis (minimo 6 caracteres).")
    return telefono


def opcion_valida(valor, campo: str, opciones, obligatorio: bool = True):
    """Comprueba que el valor este en la lista de opciones (sin importar mayusculas)."""
    if _vacio(valor):
        if obligatorio:
            raise ValidacionError(f"El campo '{campo}' es obligatorio.")
        return None
    equivalencias = {opcion.casefold(): opcion for opcion in opciones}
    clave = str(valor).strip().casefold()
    if clave not in equivalencias:
        raise ValidacionError(
            f"El campo '{campo}' debe ser uno de: {', '.join(opciones)}.")
    return equivalencias[clave]


# ------------------------------ NUMEROS ------------------------------------
def _a_entero(valor, campo: str) -> int:
    if isinstance(valor, bool):
        raise ValidacionError(f"El campo '{campo}' debe ser un numero entero.")
    try:
        return int(str(valor).strip())
    except ValueError:
        raise ValidacionError(f"El campo '{campo}' debe ser un numero entero.")


def _a_decimal(valor, campo: str) -> Decimal:
    try:
        numero = Decimal(str(valor).strip().replace(",", "."))
    except InvalidOperation:
        raise ValidacionError(f"El campo '{campo}' debe ser un numero.")
    if not numero.is_finite():
        raise ValidacionError(f"El campo '{campo}' debe ser un numero.")
    return numero


def entero_positivo(valor, campo: str, obligatorio: bool = True):
    if _vacio(valor):
        if obligatorio:
            raise ValidacionError(f"El campo '{campo}' es obligatorio.")
        return None
    numero = _a_entero(valor, campo)
    if numero <= 0:
        raise ValidacionError(f"El campo '{campo}' debe ser mayor que cero.")
    return numero


def entero_no_negativo(valor, campo: str, obligatorio: bool = False):
    if _vacio(valor):
        if obligatorio:
            raise ValidacionError(f"El campo '{campo}' es obligatorio.")
        return None
    numero = _a_entero(valor, campo)
    if numero < 0:
        raise ValidacionError(f"El campo '{campo}' no puede ser negativo.")
    return numero


def entero_en_rango(valor, campo: str, minimo: int, maximo: int,
                    obligatorio: bool = False):
    if _vacio(valor):
        if obligatorio:
            raise ValidacionError(f"El campo '{campo}' es obligatorio.")
        return None
    numero = _a_entero(valor, campo)
    if not minimo <= numero <= maximo:
        raise ValidacionError(
            f"El campo '{campo}' debe estar entre {minimo} y {maximo}.")
    return numero


def decimal_positivo(valor, campo: str, obligatorio: bool = True):
    if _vacio(valor):
        if obligatorio:
            raise ValidacionError(f"El campo '{campo}' es obligatorio.")
        return None
    numero = _a_decimal(valor, campo)
    if numero <= 0:
        raise ValidacionError(f"El campo '{campo}' debe ser mayor que cero.")
    return numero


def decimal_no_negativo(valor, campo: str, obligatorio: bool = False):
    if _vacio(valor):
        if obligatorio:
            raise ValidacionError(f"El campo '{campo}' es obligatorio.")
        return None
    numero = _a_decimal(valor, campo)
    if numero < 0:
        raise ValidacionError(f"El campo '{campo}' no puede ser negativo.")
    return numero


def decimal_en_rango(valor, campo: str, minimo, maximo, obligatorio: bool = False):
    if _vacio(valor):
        if obligatorio:
            raise ValidacionError(f"El campo '{campo}' es obligatorio.")
        return None
    numero = _a_decimal(valor, campo)
    if not minimo <= numero <= maximo:
        raise ValidacionError(
            f"El campo '{campo}' debe estar entre {minimo} y {maximo}.")
    return numero


# ------------------------------- FECHAS ------------------------------------
def fecha_opcional(valor, campo: str = "fecha", permitir_futuro: bool = False):
    """Acepta un date o un texto AAAA-MM-DD. Devuelve un objeto date."""
    if _vacio(valor):
        return None
    if isinstance(valor, datetime):
        fecha = valor.date()
    elif isinstance(valor, date):
        fecha = valor
    else:
        try:
            fecha = datetime.strptime(str(valor).strip(), "%Y-%m-%d").date()
        except ValueError:
            raise ValidacionError(
                f"El campo '{campo}' debe tener el formato AAAA-MM-DD "
                "(ejemplo: 1990-05-14).")
    if fecha.year < 1900:
        raise ValidacionError(f"El campo '{campo}' tiene un anio no valido.")
    if not permitir_futuro and fecha > date.today():
        raise ValidacionError(f"El campo '{campo}' no puede ser una fecha futura.")
    return fecha
