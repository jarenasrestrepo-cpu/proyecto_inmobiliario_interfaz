"""models/propiedad_model.py - Modelo de la tabla propiedad (hereda de BaseModel)."""
from models.base_model import BaseModel
from models.database import Resultado
from models.entities.propiedad import Propiedad


class PropiedadModel(BaseModel):
    ENTIDAD = Propiedad
    NOMBRE = "propiedad"
    SP_INSERTAR = "sp_InsertarPropiedad"
    SP_ACTUALIZAR = "sp_ActualizarPropiedad"
    SP_ELIMINAR = "sp_EliminarPropiedad"
    SP_OBTENER = "sp_ObtenerPropiedad"
    SP_LISTAR = "sp_ListarPropiedades"
    SP_BUSCAR = "sp_BuscarPropiedades"

    def _parametros(self, p: Propiedad) -> tuple:
        return (p.tipo, p.subtipo, p.direccion_completa, p.latitud, p.longitud,
                p.superficie_terreno, p.superficie_construida, p.anio_construccion,
                p.habitaciones, p.banos, p.caracteristicas_destacadas,
                p.estado_conservacion, p.situacion_legal, p.disponibilidad,
                p.precio_solicitado, p.comision_aplicable, p.foto,
                p.codigo_propietario)

    # Lo propio de esta tabla: lista de propietarios para elegir el dueno
    def listar_propietarios_catalogo(self) -> Resultado:
        return self._db.ejecutar_sp("sp_ListarCatalogoPropietarios")
