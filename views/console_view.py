
"""
console_view.py

Contiene la interfaz de consola del sistema.
Se encarga de mostrar menus, solicitar datos
y presentar los resultados al usuario.
"""


class VistaConsola:

    def mostrar_menu_principal(self):
        """Muestra el menu principal del sistema."""

        print("\n" + "=" * 45)
        print("       PROPIEDADES IDEALES")
        print("       SISTEMA INMOBILIARIO")
        print("=" * 45)
        print("1. Gestionar clientes")
        print("2. Gestionar agentes")
        print("3. Gestionar propiedades")
        print("0. Salir")
        print("=" * 45)

        return input("Seleccione una opcion: ").strip()

    def mostrar_menu_entidad(self, entidad):
        """Muestra las operaciones disponibles para una entidad."""

        print("\n" + "=" * 45)
        print(f"       GESTION DE {entidad.upper()}")
        print("=" * 45)
        print("1. Listar registros")
        print("2. Buscar registros")
        print("3. Crear registro")
        print("4. Actualizar registro")
        print("5. Eliminar registro")
        print("0. Volver al menu principal")
        print("=" * 45)

        return input("Seleccione una opcion: ").strip()

    def pedir_dato(self, mensaje):
        """Solicita un dato al usuario."""

        return input(mensaje).strip()

    def mostrar_mensaje(self, mensaje):
        """Muestra un mensaje en pantalla."""

        print(f"\n{mensaje}")

    def mostrar_resultado(self, resultado):
        """Presenta el resultado devuelto por el modelo."""

        print("\n" + "-" * 45)
        print(resultado.mensaje)

        if resultado.datos:
            print("\nDATOS:")

            for dato in resultado.datos:
                print(dato)

        print("-" * 45)
