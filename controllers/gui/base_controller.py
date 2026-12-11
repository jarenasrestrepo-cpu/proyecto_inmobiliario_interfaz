"""
controllers/gui/base_controller.py
CONTROLADOR BASE de la interfaz grafica (HERENCIA). Conecta la vista con un
modelo de este proyecto (ClienteModel, AgenteModel, PropiedadModel...) y reune
el comportamiento comun: listar, buscar, seleccionar, guardar y eliminar.

Los errores se muestran al usuario con mensajes claros:
  * ValidacionError (las entidades validan cada dato al asignarlo)
  * Resultado.exito == False (errores de la base de datos ya traducidos)
"""
from datetime import date
from decimal import Decimal

from utils.exceptions import ValidacionError


def _texto(valor) -> str:
    """Valor de la entidad -> texto para tabla / formulario."""
    if valor is None:
        return ""
    if isinstance(valor, Decimal):
        return format(valor.normalize(), "f")
    if isinstance(valor, date):
        return valor.isoformat()
    return str(valor)


class BaseGuiController:
    CATALOGOS = {}    # {campo_fk: "metodo_del_modelo_que_devuelve_el_catalogo"}

    def __init__(self, modelo, vista):
        self.modelo, self.vista = modelo, vista
        self.codigo_actual = None
        self.catalogos = {}          # {campo_fk: {codigo: nombre}}
        self.texto_busqueda = ""
        vista.vincular(seleccionar=self.al_seleccionar, nuevo=self.nuevo, guardar=self.guardar,
                       eliminar=self.eliminar, buscar=self.buscar, refrescar=self.refrescar)
        self.refrescar()
        self.nuevo()

    # ------------------------------------------------------------ ganchos
    def nueva_entidad(self):
        """Cada controlador devuelve una entidad vacia (valores temporales)."""
        raise NotImplementedError

    def tras_cambio_formulario(self):
        """Las subclases reaccionan cuando el formulario se llena o se limpia."""

    # ------------------------------------------------------------ utilidades
    def _falla(self, resultado) -> bool:
        if not resultado.exito:
            self.vista.mostrar_error("Error de base de datos", [resultado.mensaje])
            return True
        return False

    def _cargar_catalogos(self) -> bool:
        for campo, metodo in self.CATALOGOS.items():
            res = getattr(self.modelo, metodo)()
            if self._falla(res):
                return False
            self.catalogos[campo] = {d["codigo"]: d["nombre"] for d in res.datos}
            self.vista.set_opciones(campo, [f"{k} - {n}" for k, n in self.catalogos[campo].items()])
        return True

    def _a_plano(self, entidad) -> dict:
        plano = {}
        for c in self.vista.campos:
            valor = getattr(entidad, c.nombre, None)
            if c.tipo == "fk" and valor is not None:
                nombre = self.catalogos.get(c.nombre, {}).get(valor)
                plano[c.nombre] = f"{valor} - {nombre}" if nombre else str(valor)
            else:
                plano[c.nombre] = _texto(valor)
        return plano

    def _aplicar_formulario(self, entidad, datos) -> list:
        """Asigna cada campo a la entidad (que lo valida). Devuelve TODOS los errores."""
        errores = []
        for c in self.vista.campos:
            if c.modo not in ("normal", "oculto"):
                continue
            valor = datos.get(c.nombre, "").strip()
            if c.tipo == "fk" and valor:
                valor = valor.split(" - ")[0].strip()      # "3 - Nombre" -> "3"
            try:
                setattr(entidad, c.nombre, valor or None)
            except ValidacionError as error:
                errores.append(str(error))
        return errores

    # ------------------------------------------------------------ eventos
    def refrescar(self):
        if not self._cargar_catalogos():
            return
        texto = self.texto_busqueda.strip()
        res = self.modelo.buscar(texto) if texto else self.modelo.listar()
        if self._falla(res):
            return
        filas = []
        for entidad in res.datos:
            plano = self._a_plano(entidad)
            filas.append((str(entidad.codigo), [plano[c.nombre] for c in self.vista.columnas]))
        self.vista.cargar_tabla(filas)
        if self.codigo_actual:
            self.vista.seleccionar_fila(str(self.codigo_actual), notificar=False)

    def buscar(self, texto):
        self.texto_busqueda = texto
        self.refrescar()

    def al_seleccionar(self, iid):
        res = self.modelo.obtener(iid)
        if self._falla(res):
            return
        entidad = res.primero
        self.codigo_actual = entidad.codigo
        self.vista.llenar_formulario(self._a_plano(entidad))
        self.vista.set_estado(f"Editando {self.modelo.NOMBRE} (codigo {entidad.codigo})")
        self.tras_cambio_formulario()

    def nuevo(self):
        self.codigo_actual = None
        self.vista.deseleccionar()
        self.vista.limpiar_formulario()
        self.vista.set_estado(f"Modo: nuevo {self.modelo.NOMBRE}")
        self.tras_cambio_formulario()

    def guardar(self):
        datos = self.vista.obtener_formulario()
        if self.codigo_actual:
            res = self.modelo.obtener(self.codigo_actual)
            if self._falla(res):
                return
            entidad = res.primero
        else:
            entidad = self.nueva_entidad()

        errores = self._aplicar_formulario(entidad, datos)
        if errores:
            self.vista.mostrar_error("Datos no validos", errores)
            return

        res = self.modelo.actualizar(entidad) if self.codigo_actual else self.modelo.insertar(entidad)
        if self._falla(res):
            return
        self.codigo_actual = entidad.codigo
        self.texto_busqueda = ""
        self.vista.var_busqueda.set("")
        self.refrescar()
        self.vista.seleccionar_fila(str(entidad.codigo), notificar=False)
        self.vista.set_estado(f"Editando {self.modelo.NOMBRE} (codigo {entidad.codigo})")
        self.tras_cambio_formulario()
        self.vista.mostrar_info(res.mensaje)

    def eliminar(self):
        if not self.codigo_actual:
            self.vista.mostrar_aviso(f"Seleccione primero un {self.modelo.NOMBRE} de la tabla.")
            return
        if not self.vista.confirmar(f"¿Eliminar el {self.modelo.NOMBRE} seleccionado? "
                                    "Esta accion no se puede deshacer."):
            return
        res = self.modelo.eliminar(self.codigo_actual)
        if self._falla(res):
            return
        self.nuevo()
        self.refrescar()
        self.vista.mostrar_info(res.mensaje)
