"""models/agente_model.py - Modelo de la tabla agente (hereda de BaseModel)."""
from models.base_model import BaseModel
from models.entities.agente import Agente


class AgenteModel(BaseModel):
    ENTIDAD = Agente
    NOMBRE = "agente"
    SP_INSERTAR = "sp_InsertarAgente"
    SP_ACTUALIZAR = "sp_ActualizarAgente"
    SP_ELIMINAR = "sp_EliminarAgente"
    SP_OBTENER = "sp_ObtenerAgente"
    SP_LISTAR = "sp_ListarAgentes"
    SP_BUSCAR = "sp_BuscarAgentes"

    def _parametros(self, a: Agente) -> tuple:
        return (a.nombres, a.apellidos, a.documento_identidad, a.fecha_nacimiento,
                a.direccion, a.telefono, a.correo, a.licencia_profesional,
                a.especializacion, a.comision_pactada, a.evaluacion_desempeno)
