"""
models/entities/cliente.py
Cliente HEREDA de Persona: agrega lo propio de un cliente de la inmobiliaria.
"""
from models.entities.persona import Persona
from utils import validaciones as v

URGENCIAS = ("Alta", "Media", "Baja")


class Cliente(Persona):
    def __init__(self, nombres, telefono=None, correo=None,
                 presupuesto_aproximado=None, zona_interes=None,
                 tipo_propiedad_buscada=None, caracteristicas_deseadas=None,
                 urgencia_busqueda=None, origen_contacto=None,
                 codigo_empleado=None, codigo=None, agente_responsable=None):
        super().__init__(nombres, telefono, correo, codigo)
        self.presupuesto_aproximado = presupuesto_aproximado
        self.zona_interes = zona_interes
        self.tipo_propiedad_buscada = tipo_propiedad_buscada
        self.caracteristicas_deseadas = caracteristicas_deseadas
        self.urgencia_busqueda = urgencia_busqueda
        self.origen_contacto = origen_contacto
        self.codigo_empleado = codigo_empleado
        self.__agente_responsable = agente_responsable   # solo lectura (viene de la BD)

    @property
    def presupuesto_aproximado(self):
        return self.__presupuesto

    @presupuesto_aproximado.setter
    def presupuesto_aproximado(self, valor):
        self.__presupuesto = v.decimal_no_negativo(valor, "presupuesto aproximado")

    @property
    def zona_interes(self):
        return self.__zona_interes

    @zona_interes.setter
    def zona_interes(self, valor):
        self.__zona_interes = v.texto_opcional(valor, "zona de interes", 150)

    @property
    def tipo_propiedad_buscada(self):
        return self.__tipo_buscado

    @tipo_propiedad_buscada.setter
    def tipo_propiedad_buscada(self, valor):
        self.__tipo_buscado = v.texto_opcional(valor, "tipo de propiedad buscada", 100)

    @property
    def caracteristicas_deseadas(self):
        return self.__caracteristicas

    @caracteristicas_deseadas.setter
    def caracteristicas_deseadas(self, valor):
        self.__caracteristicas = v.texto_opcional(valor, "caracteristicas deseadas")

    @property
    def urgencia_busqueda(self):
        return self.__urgencia

    @urgencia_busqueda.setter
    def urgencia_busqueda(self, valor):
        self.__urgencia = v.opcion_valida(valor, "urgencia", URGENCIAS, obligatorio=False)

    @property
    def origen_contacto(self):
        return self.__origen

    @origen_contacto.setter
    def origen_contacto(self, valor):
        self.__origen = v.texto_opcional(valor, "origen de contacto", 100)

    @property
    def codigo_empleado(self):
        return self.__codigo_empleado

    @codigo_empleado.setter
    def codigo_empleado(self, valor):
        self.__codigo_empleado = v.entero_positivo(valor, "codigo del agente", obligatorio=False)

    @property
    def agente_responsable(self):
        return self.__agente_responsable or "Sin Asignar"

    def to_dict(self) -> dict:
        datos = super().to_dict()
        datos.update({
            "presupuesto_aproximado": self.presupuesto_aproximado,
            "zona_interes": self.zona_interes,
            "tipo_propiedad_buscada": self.tipo_propiedad_buscada,
            "caracteristicas_deseadas": self.caracteristicas_deseadas,
            "urgencia_busqueda": self.urgencia_busqueda,
            "origen_contacto": self.origen_contacto,
            "codigo_empleado": self.codigo_empleado,
            "agente_responsable": self.agente_responsable,
        })
        return datos

    def __str__(self) -> str:
        presupuesto = f"{self.presupuesto_aproximado:,.2f}" if self.presupuesto_aproximado is not None else "-"
        return (f"[{self.codigo}] {self.nombres} | Tel: {self.telefono or '-'} | "
                f"Zona: {self.zona_interes or '-'} | Presupuesto: {presupuesto} | "
                f"Agente: {self.agente_responsable}")

    @classmethod
    def desde_fila(cls, fila: dict):
        return cls(
            nombres=fila["nombres"],
            telefono=fila["telefono"],
            correo=fila["correo"],
            presupuesto_aproximado=fila["presupuesto_aproximado"],
            zona_interes=fila["zona_interes"],
            tipo_propiedad_buscada=fila["tipo_propiedad_buscada"],
            caracteristicas_deseadas=fila["caracteristicas_deseadas"],
            urgencia_busqueda=fila["urgencia_busqueda"],
            origen_contacto=fila["origen_contacto"],
            codigo_empleado=fila["codigo_empleado"],
            codigo=fila["codigo_cliente"],
            agente_responsable=fila.get("agente_responsable"),
        )
