"""
models/base_model.py
CLASE BASE de todos los modelos (HERENCIA). Contiene el comportamiento comun:
listar, buscar, obtener, insertar, actualizar y eliminar, a partir del nombre
de los procedimientos almacenados. Cada modelo hijo solo indica sus nombres
de procedimientos y como convertir su entidad en parametros.
"""
from models.database import Database, Resultado
from utils import validaciones as v
from utils.exceptions import ValidacionError


class BaseModel:
    # Los modelos hijos sobrescriben estos atributos
    ENTIDAD = None            # clase de entidad (Cliente, Agente...)
    NOMBRE = "registro"       # nombre para los mensajes
    SP_INSERTAR = None
    SP_ACTUALIZAR = None
    SP_ELIMINAR = None
    SP_OBTENER = None
    SP_LISTAR = None
    SP_BUSCAR = None

    def __init__(self, db: Database | None = None):
        self._db = db or Database()

    # --- Metodo que cada hijo debe implementar -----------------------------
    def _parametros(self, entidad) -> tuple:
        """Valores de la entidad, en el orden que espera el procedimiento."""
        raise NotImplementedError("El modelo hijo debe definir _parametros().")

    # --- Conversion de filas (diccionarios) a objetos entidad ---------------
    def _a_entidades(self, resultado: Resultado) -> Resultado:
        if not resultado.exito:
            return resultado
        try:
            resultado.datos = [self.ENTIDAD.desde_fila(fila) for fila in resultado.datos]
        except ValidacionError as error:
            return Resultado.fallido(
                f"Hay datos de {self.NOMBRE} guardados con valores no validos: {error}")
        return resultado

    # --- Consultas -----------------------------------------------------------
    def listar(self) -> Resultado:
        return self._a_entidades(self._db.ejecutar_sp(self.SP_LISTAR))

    def buscar(self, texto) -> Resultado:
        try:
            texto = v.texto_obligatorio(texto, "texto de busqueda", 150)
        except ValidacionError as error:
            return Resultado.fallido(str(error))
        return self._a_entidades(self._db.ejecutar_sp(self.SP_BUSCAR, (texto,)))

    def obtener(self, codigo) -> Resultado:
        try:
            codigo = v.entero_positivo(codigo, "codigo")
        except ValidacionError as error:
            return Resultado.fallido(str(error))
        resultado = self._a_entidades(self._db.ejecutar_sp(self.SP_OBTENER, (codigo,)))
        if resultado.exito and not resultado.datos:
            return Resultado.fallido(f"No existe un registro de {self.NOMBRE} con el codigo {codigo}.")
        return resultado

    # --- Operaciones que modifican datos -------------------------------------
    def insertar(self, entidad) -> Resultado:
        if not isinstance(entidad, self.ENTIDAD):
            return Resultado.fallido(f"Se esperaba un objeto de tipo {self.ENTIDAD.__name__}.")
        # El ultimo parametro (0) es el OUT donde el procedimiento devuelve el codigo nuevo
        resultado = self._db.ejecutar_sp(self.SP_INSERTAR, self._parametros(entidad) + (0,))
        if resultado.exito:
            entidad.codigo = resultado.salidas[-1]
            resultado.datos = [entidad]
            resultado.mensaje = f"Registro de {self.NOMBRE} creado con codigo {entidad.codigo}."
        return resultado

    def actualizar(self, entidad) -> Resultado:
        if not isinstance(entidad, self.ENTIDAD):
            return Resultado.fallido(f"Se esperaba un objeto de tipo {self.ENTIDAD.__name__}.")
        if entidad.codigo is None:
            return Resultado.fallido("No se puede actualizar: falta el codigo del registro.")
        resultado = self._db.ejecutar_sp(
            self.SP_ACTUALIZAR, (entidad.codigo,) + self._parametros(entidad))
        if resultado.exito:
            resultado.datos = [entidad]
            resultado.mensaje = f"Registro de {self.NOMBRE} actualizado correctamente."
        return resultado

    def eliminar(self, codigo) -> Resultado:
        try:
            codigo = v.entero_positivo(codigo, "codigo")
        except ValidacionError as error:
            return Resultado.fallido(str(error))
        resultado = self._db.ejecutar_sp(self.SP_ELIMINAR, (codigo,))
        if resultado.exito:
            resultado.mensaje = f"Se elimino el registro de {self.NOMBRE} con codigo {codigo}."
        return resultado
