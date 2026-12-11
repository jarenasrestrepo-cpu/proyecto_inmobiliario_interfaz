
from views.console_view import VistaConsola

from controllers.cliente_controller import ClienteController
from controllers.agente_controller import AgenteController
from controllers.propiedad_controller import PropiedadController

from utils.exceptions import ConfiguracionError


def main():
    vista = VistaConsola()

    while True:
        opcion = vista.mostrar_menu_principal()

        if opcion == "1":
            controlador = ClienteController(vista=vista)
            controlador.ejecutar()

        elif opcion == "2":
            controlador = AgenteController(vista=vista)
            controlador.ejecutar()

        elif opcion == "3":
            controlador = PropiedadController(vista=vista)
            controlador.ejecutar()

        elif opcion == "0":
            vista.mostrar_mensaje(
                "Gracias por utilizar el sistema inmobiliario."
            )
            break

        else:
            vista.mostrar_mensaje(
                "Opcion no valida. Intente nuevamente."
            )


if __name__ == "__main__":
    try:
        main()

    except ConfiguracionError as error:
        print(f"Error de configuracion: {error}")

    except KeyboardInterrupt:
        print("\nPrograma interrumpido por el usuario.")
