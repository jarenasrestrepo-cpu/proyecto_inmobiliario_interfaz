
from models.propiedad_model import PropiedadModel
from models.entities.propiedad import Propiedad
from views.console_view import VistaConsola
from utils.exceptions import ValidacionError


class PropiedadController:

    def __init__(self, vista=None, modelo=None):
        self.vista = vista or VistaConsola()
        self.modelo = modelo or PropiedadModel()

    def ejecutar(self):
        while True:
            opcion = self.vista.mostrar_menu_entidad("propiedades")

            if opcion == "1":
                self.listar_propiedades()
            elif opcion == "2":
                self.buscar_propiedades()
            elif opcion == "3":
                self.crear_propiedad()
            elif opcion == "4":
                self.actualizar_propiedad()
            elif opcion == "5":
                self.eliminar_propiedad()
            elif opcion == "0":
                break
            else:
                self.vista.mostrar_mensaje(
                    "Opcion no valida. Intente nuevamente."
                )

    def listar_propiedades(self):
        resultado = self.modelo.listar()
        self.vista.mostrar_resultado(resultado)

    def buscar_propiedades(self):
        texto = self.vista.pedir_dato(
            "Ingrese la direccion o texto que desea buscar: "
        )

        resultado = self.modelo.buscar(texto)
        self.vista.mostrar_resultado(resultado)

    def _solicitar_atributo(
        self, propiedad, atributo, etiqueta,
        conservar_si_vacio=False
    ):
        while True:
            valor_actual = getattr(propiedad, atributo)

            mensaje = f"Ingrese {etiqueta}"

            if conservar_si_vacio:
                valor_mostrar = (
                    valor_actual
                    if valor_actual is not None
                    else "Sin dato"
                )
                mensaje += f" [{valor_mostrar}]"

            valor = self.vista.pedir_dato(mensaje + ": ")

            if conservar_si_vacio and valor == "":
                return

            if valor == "":
                valor = None

            try:
                setattr(propiedad, atributo, valor)
                return

            except ValidacionError as error:
                self.vista.mostrar_mensaje(
                    f"Error de validacion: {error}"
                )
                self.vista.mostrar_mensaje(
                    "Por favor, ingrese nuevamente el dato."
                )

    def _solicitar_datos_propiedad(
        self, propiedad, conservar_si_vacio=False
    ):
        campos = [
            ("tipo", "el tipo (VIVIENDA, COMERCIAL, TERRENO o INDUSTRIAL)"),
            ("subtipo", "el subtipo (DEPARTAMENTO, CASA, LOCAL u OFICINA)"),
            ("direccion_completa", "la direccion completa"),
            ("latitud", "la latitud"),
            ("longitud", "la longitud"),
            ("superficie_terreno", "la superficie del terreno"),
            ("superficie_construida", "la superficie construida"),
            ("anio_construccion", "el año de construccion"),
            ("habitaciones", "el numero de habitaciones"),
            ("banos", "el numero de baños"),
            ("caracteristicas_destacadas", "las caracteristicas destacadas"),
            ("estado_conservacion", "el estado de conservacion"),
            ("situacion_legal", "la situacion legal"),
            ("disponibilidad", "la disponibilidad (VENTA, ALQUILER o AMBAS)"),
            ("precio_solicitado", "el precio solicitado"),
            ("comision_aplicable", "la comision aplicable"),
            ("foto", "la ruta de la fotografia"),
            ("codigo_propietario", "el codigo del propietario"),
        ]

        for atributo, etiqueta in campos:

            if atributo == "codigo_propietario":
                self.vista.mostrar_mensaje(
                    "Catalogo de propietarios disponibles:"
                )
                catalogo = self.modelo.listar_propietarios_catalogo()
                self.vista.mostrar_resultado(catalogo)

            self._solicitar_atributo(
                propiedad,
                atributo,
                etiqueta,
                conservar_si_vacio
            )

    def crear_propiedad(self):
        propiedad = Propiedad(
            tipo="VIVIENDA",
            direccion_completa="Temporal",
            disponibilidad="VENTA",
            precio_solicitado=1,
            codigo_propietario=1
        )

        self.vista.mostrar_mensaje(
            "Ingrese los datos de la nueva propiedad."
        )

        self._solicitar_datos_propiedad(propiedad)

        resultado = self.modelo.insertar(propiedad)
        self.vista.mostrar_resultado(resultado)

    def actualizar_propiedad(self):
        codigo = self.vista.pedir_dato(
            "Ingrese el codigo de la propiedad que desea actualizar: "
        )

        resultado = self.modelo.obtener(codigo)

        if not resultado.exito:
            self.vista.mostrar_resultado(resultado)
            return

        propiedad = resultado.primero

        self.vista.mostrar_mensaje(
            "Ingrese los nuevos datos. "
            "Presione Enter para conservar el valor actual."
        )

        self._solicitar_datos_propiedad(
            propiedad,
            conservar_si_vacio=True
        )

        resultado = self.modelo.actualizar(propiedad)
        self.vista.mostrar_resultado(resultado)

    def eliminar_propiedad(self):
        codigo = self.vista.pedir_dato(
            "Ingrese el codigo de la propiedad que desea eliminar: "
        )

        confirmacion = self.vista.pedir_dato(
            "¿Esta seguro de eliminar esta propiedad? (S/N): "
        ).upper()

        if confirmacion != "S":
            self.vista.mostrar_mensaje("Operacion cancelada.")
            return

        resultado = self.modelo.eliminar(codigo)
        self.vista.mostrar_resultado(resultado)
