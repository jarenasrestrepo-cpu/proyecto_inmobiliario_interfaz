
"""
agente_controller.py

Controlador encargado de coordinar las operaciones
de agentes entre la vista de consola y el modelo.
"""

from models.agente_model import AgenteModel
from models.entities.agente import Agente
from views.console_view import VistaConsola
from utils.exceptions import ValidacionError


class AgenteController:

    def __init__(self, vista=None, modelo=None):
        self.vista = vista or VistaConsola()
        self.modelo = modelo or AgenteModel()

    def ejecutar(self):
        """Muestra el menu de agentes y coordina sus operaciones."""

        while True:
            opcion = self.vista.mostrar_menu_entidad("agentes")

            if opcion == "1":
                self.listar_agentes()
            elif opcion == "2":
                self.buscar_agentes()
            elif opcion == "3":
                self.crear_agente()
            elif opcion == "4":
                self.actualizar_agente()
            elif opcion == "5":
                self.eliminar_agente()
            elif opcion == "0":
                break
            else:
                self.vista.mostrar_mensaje(
                    "Opcion no valida. Intente nuevamente."
                )

    def listar_agentes(self):
        resultado = self.modelo.listar()
        self.vista.mostrar_resultado(resultado)

    def buscar_agentes(self):
        texto = self.vista.pedir_dato(
            "Ingrese el nombre o texto que desea buscar: "
        )
        resultado = self.modelo.buscar(texto)
        self.vista.mostrar_resultado(resultado)

    def _solicitar_atributo(
        self, agente, atributo, etiqueta,
        conservar_si_vacio=False
    ):
        """Solicita un dato y repite si hay errores de validacion."""

        while True:
            valor_actual = getattr(agente, atributo)

            mensaje = f"Ingrese {etiqueta}"

            if conservar_si_vacio:
                mensaje += f" [{valor_actual or 'Sin dato'}]"

            valor = self.vista.pedir_dato(mensaje + ": ")

            if conservar_si_vacio and valor == "":
                return

            if valor == "":
                valor = None

            try:
                setattr(agente, atributo, valor)
                return

            except ValidacionError as error:
                self.vista.mostrar_mensaje(
                    f"Error de validacion: {error}"
                )
                self.vista.mostrar_mensaje(
                    "Por favor, ingrese nuevamente el dato."
                )

    def _solicitar_datos_agente(
        self, agente, conservar_si_vacio=False
    ):
        """Solicita los datos propios y heredados del agente."""

        campos = [
            ("nombres", "los nombres"),
            ("apellidos", "los apellidos"),
            ("documento_identidad", "el documento de identidad"),
            ("fecha_nacimiento", "la fecha de nacimiento (AAAA-MM-DD)"),
            ("direccion", "la direccion"),
            ("telefono", "el telefono"),
            ("correo", "el correo"),
            ("licencia_profesional", "la licencia profesional"),
            ("especializacion", "la especializacion"),
            ("comision_pactada", "la comision pactada (%)"),
            ("evaluacion_desempeno", "la evaluacion de desempeno (0 a 10)"),
        ]

        for atributo, etiqueta in campos:
            self._solicitar_atributo(
                agente,
                atributo,
                etiqueta,
                conservar_si_vacio
            )

    def crear_agente(self):
        """Crea un agente nuevo."""

        agente = Agente(
            nombres="Temporal",
            apellidos="Temporal",
            documento_identidad="Temporal"
        )

        self.vista.mostrar_mensaje(
            "Ingrese los datos del nuevo agente."
        )

        self._solicitar_datos_agente(agente)

        resultado = self.modelo.insertar(agente)
        self.vista.mostrar_resultado(resultado)

    def actualizar_agente(self):
        """Actualiza los datos de un agente existente."""

        codigo = self.vista.pedir_dato(
            "Ingrese el codigo del agente que desea actualizar: "
        )

        resultado = self.modelo.obtener(codigo)

        if not resultado.exito:
            self.vista.mostrar_resultado(resultado)
            return

        agente = resultado.primero

        self.vista.mostrar_mensaje(
            "Ingrese los nuevos datos. Presione Enter "
            "para conservar el valor actual."
        )

        self._solicitar_datos_agente(
            agente,
            conservar_si_vacio=True
        )

        resultado = self.modelo.actualizar(agente)
        self.vista.mostrar_resultado(resultado)

    def eliminar_agente(self):
        """Elimina un agente mediante su codigo."""

        codigo = self.vista.pedir_dato(
            "Ingrese el codigo del agente que desea eliminar: "
        )

        confirmacion = self.vista.pedir_dato(
            "¿Esta seguro de eliminar este agente? (S/N): "
        ).upper()

        if confirmacion != "S":
            self.vista.mostrar_mensaje("Operacion cancelada.")
            return

        resultado = self.modelo.eliminar(codigo)
        self.vista.mostrar_resultado(resultado)
