from .operacion import Operacion, OperacionModel

class CalculadoraService:
    def __init__(self):
        self.operacion_model = OperacionModel()

    def obtener_todas(self):
        return self.operacion_model.list()

    def obtener_por_id(self, id):
        return self.operacion_model.get(id)

    def crear(self, descripcion, valor):
        oper = Operacion(descripcion=descripcion, valor=valor)
        return self.operacion_model.create(oper)

    def actualizar(self, id, descripcion, valor):
        oper = Operacion(id=id, descripcion=descripcion, valor=valor)
        return self.operacion_model.update(oper)

    def eliminar(self, id):
        return self.operacion_model.delete(id)
