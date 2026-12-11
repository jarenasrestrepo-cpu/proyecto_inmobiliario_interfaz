"""
config.py
Lee la configuracion de la base de datos desde el archivo .env.
Asi las credenciales NO quedan escritas en el codigo fuente.
"""
import os
from pathlib import Path

from dotenv import load_dotenv

from utils.exceptions import ConfiguracionError

# Busca el .env en la misma carpeta que este archivo
load_dotenv(Path(__file__).resolve().parent / ".env")


def obtener_config_bd() -> dict:
    """Devuelve los datos de conexion o lanza ConfiguracionError si faltan."""
    usuario = os.getenv("DB_USER")
    base_datos = os.getenv("DB_NAME")

    faltantes = [nombre for nombre, valor in (("DB_USER", usuario),
                                              ("DB_NAME", base_datos)) if not valor]
    if faltantes:
        raise ConfiguracionError(
            "Faltan variables en el archivo .env: " + ", ".join(faltantes)
            + ". Copie .env.example como .env y complete los datos."
        )

    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": usuario,
        "password": os.getenv("DB_PASSWORD", ""),
        "database": base_datos,
        "charset": "utf8mb4",
        "connection_timeout": 5,
    }
