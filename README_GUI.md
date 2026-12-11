# Interfaz grafica (Tkinter) para proyecto_mvc

Usa TUS modelos (`ClienteModel`, `AgenteModel`, `PropiedadModel`), tu `Database`
(procedimientos almacenados), tu `.env` y tus validaciones. No se modifico ningun archivo existente.

## Ejecutar
1. Asegurese de que MySQL este encendido y de haber corrido los scripts `sql/01` a `sql/06`.
2. Tenga su archivo `.env` en esta carpeta (use `.env.example` como guia).
3. `pip install -r requirements.txt`   (se agrego Pillow)
4. Clic derecho en `main_gui.py` > Run.   (`main_consola.py` sigue funcionando igual)

esta es la informacion y no puse contraseña
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_NAME=propiedades_ideales


## Archivos nuevos
- `main_gui.py`
- `views/gui/` : `base_view.py` (vista base), `modulos.py`, `ventana_principal.py`
- `controllers/gui/` : `base_controller.py` (controlador base), `modulos.py`
- `utils/imagenes.py`   (Pillow: validar, guardar y mostrar la foto)
- `imagenes/propiedades/` (aqui se guardan las fotos; en la BD queda la ruta en `propiedad.foto`)
- `.env.example`, `README_GUI.md`

## Archivo modificado
- `requirements.txt`: se agrego la linea `Pillow>=10.0`
