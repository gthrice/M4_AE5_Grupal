class Bicicleta:
    def __init__(self, id_bicicleta, tipo,disponible,precio):
        self.id_bicicleta = id_bicicleta
        self.tipo = tipo
        self.disponible = disponible
        self.precio = precio

    def __str__(self):
        return f"ID: {self.id_bicicleta}, Tipo: {self.tipo}, Disponible: {self.disponible}, Precio: {self.precio}"

    def cambiar_disponibilidad(self, disponible):
        self.disponible = disponible
