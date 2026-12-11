"""models/cliente_model.py - Modelo de la tabla cliente (hereda de BaseModel)."""
from models.base_model import BaseModel
from models.database import Resultado
from models.entities.cliente import Cliente


class ClienteModel(BaseModel):
    ENTIDAD = Cliente
    NOMBRE = "cliente"
    SP_INSERTAR = "sp_InsertarCliente"
    SP_ACTUALIZAR = "sp_ActualizarCliente"
    SP_ELIMINAR = "sp_EliminarCliente"
    SP_OBTENER = "sp_ObtenerCliente"
    SP_LISTAR = "sp_ListarClientes"
    SP_BUSCAR = "sp_BuscarClientes"

    def _parametros(self, c: Cliente) -> tuple:
        return (c.nombres, c.telefono, c.correo, c.presupuesto_aproximado,
                c.zona_interes, c.tipo_propiedad_buscada, c.caracteristicas_deseadas,
                c.urgencia_busqueda, c.origen_contacto, c.codigo_empleado)

    # Lo propio de esta tabla: lista de agentes para elegir el responsable
    def listar_agentes_catalogo(self) -> Resultado:
        return self._db.ejecutar_sp("sp_ListarCatalogoAgentes")
