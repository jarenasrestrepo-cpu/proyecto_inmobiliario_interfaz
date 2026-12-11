"""
utils/imagenes.py
Manejo de imagenes con Pillow: validar, guardar y mostrar la foto de una propiedad.

La ruta se guarda en la columna propiedad.foto de forma RELATIVA a la carpeta del
proyecto (ej. 'imagenes/propiedades/a1b2c3.jpg'), igual que los datos de prueba.
"""
import shutil
import uuid
from pathlib import Path

from PIL import Image, ImageTk, UnidentifiedImageError

from utils.exceptions import ValidacionError

RAIZ = Path(__file__).resolve().parent.parent
CARPETA_RELATIVA = "imagenes/propiedades"
EXTENSIONES = (".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp")
MAX_MB = 8


def ruta_absoluta(ruta_relativa: str) -> Path:
    ruta = Path(ruta_relativa)
    return ruta if ruta.is_absolute() else RAIZ / ruta


def guardar_imagen(ruta_origen) -> str:
    """Valida la imagen y la copia a imagenes/propiedades. Devuelve la ruta relativa."""
    origen = Path(ruta_origen)
    if not origen.is_file():
        raise ValidacionError("El archivo seleccionado no existe.")
    if origen.suffix.lower() not in EXTENSIONES:
        raise ValidacionError("Formato no soportado. Use: " + ", ".join(EXTENSIONES))
    if origen.stat().st_size > MAX_MB * 1024 * 1024:
        raise ValidacionError(f"La imagen supera el maximo de {MAX_MB} MB.")
    try:
        with Image.open(origen) as img:
            img.verify()                     # comprueba que realmente sea una imagen
    except (UnidentifiedImageError, OSError, SyntaxError):
        raise ValidacionError("El archivo no es una imagen valida o esta danado.")

    nombre = f"{uuid.uuid4().hex[:12]}{origen.suffix.lower()}"
    destino = RAIZ / CARPETA_RELATIVA / nombre
    try:
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(origen, destino)
    except OSError as error:
        raise ValidacionError(f"No se pudo guardar la imagen: {error}")
    return f"{CARPETA_RELATIVA}/{nombre}"


def cargar_miniatura(ruta_relativa: str, tam=(300, 220)):
    """Devuelve un ImageTk.PhotoImage ajustado a 'tam' (lanza OSError si no existe)."""
    with Image.open(ruta_absoluta(ruta_relativa)) as img:
        img = img.convert("RGB")
        img.thumbnail(tam, Image.LANCZOS)
        return ImageTk.PhotoImage(img)
