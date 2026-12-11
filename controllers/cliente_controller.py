
"""
cliente_controller.py

Controlador encargado de coordinar las operaciones
de clientes entre la vista de consola y el modelo.
"""

from models.cliente_model import ClienteModel
from models.entities.cliente import Cliente
from views.console_view import VistaConsola
from utils.exceptions import ValidacionError


class ClienteController:

    def __init__(self, vista=None, modelo=None):
        self.vista = vista or VistaConsola()
        self.modelo = modelo or ClienteModel()

    def ejecutar(self):
        """Muestra el menu de clientes y coordina sus operaciones."""

        while True:
            opcion = self.vista.mostrar_menu_entidad("clientes")

            if opcion == "1":
                self.listar_clientes()

            elif opcion == "2":
                self.buscar_clientes()

            elif opcion == "3":
                self.crear_cliente()

            elif opcion == "4":
                self.actualizar_cliente()

            elif opcion == "5":
                self.eliminar_cliente()

            elif opcion == "0":
                break

            else:
                self.vista.mostrar_mensaje(
                    "Opcion no valida. Intente nuevamente."
                )

    def listar_clientes(self):
        """Consulta y muestra todos los clientes."""

        resultado = self.modelo.listar()
        self.vista.mostrar_resultado(resultado)

    def buscar_clientes(self):
        """Busca clientes por un texto."""

        texto = self.vista.pedir_dato(
            "Ingrese el nombre o texto que desea buscar: "
        )

        resultado = self.modelo.buscar(texto)
        self.vista.mostrar_resultado(resultado)

    def _solicitar_atributo(
        self, cliente, atributo, etiqueta,
        conservar_si_vacio=False
    ):
        """
        Solicita un dato y lo asigna al cliente.
        Si hay un error de validacion, vuelve a pedirlo.
        """

        while True:
            valor_actual = getattr(cliente, atributo)

            mensaje = f"Ingrese {etiqueta}"

            if conservar_si_vacio:
                mensaje += f" [{valor_actual or 'Sin dato'}]"

            mensaje += ": "

            valor = self.vista.pedir_dato(mensaje)

            # En una actualizacion, Enter conserva el valor anterior.
            if conservar_si_vacio and valor == "":
                return

            # En los campos opcionales, Enter deja el valor vacio.
            if valor == "":
                valor = None

            try:
                setattr(cliente, atributo, valor)
                return

            except ValidacionError as error:
                self.vista.mostrar_mensaje(
                    f"Error de validacion: {error}"
                )
                self.vista.mostrar_mensaje(
                    "Por favor, ingrese nuevamente el dato."
                )

    def _solicitar_datos_cliente(
        self, cliente, conservar_si_vacio=False
    ):
        """Solicita los datos propios y heredados del cliente."""

        campos = [
            ("nombres", "los nombres"),
            ("telefono", "el telefono"),
            ("correo", "el correo"),
            ("presupuesto_aproximado", "el presupuesto aproximado"),
            ("zona_interes", "la zona de interes"),
            ("tipo_propiedad_buscada", "el tipo de propiedad buscada"),
            ("caracteristicas_deseadas", "las caracteristicas deseadas"),
            ("urgencia_busqueda", "la urgencia (Alta, Media o Baja)"),
            ("origen_contacto", "el origen del contacto"),
            ("codigo_empleado", "el codigo del agente responsable"),
        ]

        for atributo, etiqueta in campos:
            self._solicitar_atributo(
                cliente,
                atributo,
                etiqueta,
                conservar_si_vacio
            )

    def crear_cliente(self):
        """Crea un cliente nuevo."""

        cliente = Cliente(nombres="Temporal")

        self.vista.mostrar_mensaje(
            "Ingrese los datos del nuevo cliente."
        )

        self._solicitar_datos_cliente(cliente)

        resultado = self.modelo.insertar(cliente)
        self.vista.mostrar_resultado(resultado)

    def actualizar_cliente(self):
        """Actualiza los datos de un cliente existente."""

        codigo = self.vista.pedir_dato(
            "Ingrese el codigo del cliente que desea actualizar: "
        )

        resultado = self.modelo.obtener(codigo)

        if not resultado.exito:
            self.vista.mostrar_resultado(resultado)
            return

        cliente = resultado.primero

        self.vista.mostrar_mensaje(
            "Ingrese los nuevos datos. Presione Enter "
            "para conservar el valor actual."
        )

        self._solicitar_datos_cliente(
            cliente,
            conservar_si_vacio=True
        )

        resultado = self.modelo.actualizar(cliente)
        self.vista.mostrar_resultado(resultado)

    def eliminar_cliente(self):
        """Elimina un cliente mediante su codigo."""

        codigo = self.vista.pedir_dato(
            "Ingrese el codigo del cliente que desea eliminar: "
        )

        confirmacion = self.vista.pedir_dato(
            "¿Esta seguro de eliminar este cliente? (S/N): "
        ).upper()

        if confirmacion != "S":
            self.vista.mostrar_mensaje(
                "Operacion cancelada."
            )
            return

        resultado = self.modelo.eliminar(codigo)
        self.vista.mostrar_resultado(resultado)
