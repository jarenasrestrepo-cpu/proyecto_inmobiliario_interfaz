"""
main_gui.py
Punto de entrada de la interfaz grafica (Tkinter).
Ejecutar con clic derecho > Run 'main_gui'.  (main_consola.py sigue funcionando igual.)
"""
import sys
from tkinter import messagebox

from config import obtener_config_bd
from controllers.gui.modulos import AgenteGuiController, ClienteGuiController, PropiedadGuiController
from models.agente_model import AgenteModel
from models.cliente_model import ClienteModel
from models.database import Database
from models.propiedad_model import PropiedadModel
from utils.exceptions import ConfiguracionError
from views.gui.modulos import AgenteView, ClienteView, PropiedadView
from views.gui.ventana_principal import VentanaPrincipal


def main():
    ventana = VentanaPrincipal()

    # 1) Verifica la configuracion (.env) y la conexion ANTES de mostrar las pestanas
    ventana.withdraw()
    try:
        config = obtener_config_bd()
    except ConfiguracionError as error:
        messagebox.showerror("Error de configuracion", str(error))
        sys.exit(1)

    prueba = Database().ejecutar_sp("sp_ListarCatalogoAgentes")
    if not prueba.exito:
        messagebox.showerror("No se pudo conectar a la base de datos", prueba.mensaje)
        sys.exit(1)
    ventana.deiconify()
    ventana.set_estado(f"Conectado a MySQL  |  servidor: {config['host']}:{config['port']}  |  "
                       f"base de datos: {config['database']}")

    # 2) Una pestana por modulo: (titulo, modelo, vista, controlador)
    modulos = [
        ("Clientes", ClienteModel, ClienteView, ClienteGuiController),
        ("Agentes", AgenteModel, AgenteView, AgenteGuiController),
        ("Propiedades", PropiedadModel, PropiedadView, PropiedadGuiController),
    ]
    controladores = {}
    for titulo, Modelo, Vista, Controlador in modulos:
        vista = Vista(ventana.notebook)
        ventana.agregar_pestana(vista, titulo)
        controladores[str(vista)] = Controlador(Modelo(), vista)

    # 3) Evento: al entrar a una pestana se recargan sus datos y listas
    def al_cambiar_pestana(_evento):
        controlador = controladores.get(ventana.notebook.select())
        if controlador:
            controlador.refrescar()

    ventana.notebook.bind("<<NotebookTabChanged>>", al_cambiar_pestana)
    ventana.mainloop()


if __name__ == "__main__":
    main()
