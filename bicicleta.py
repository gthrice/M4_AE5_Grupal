class Bicicleta:
    _inventario = []

    def __init__(self, id_bicicleta, tipo, disponible=True, precio_por_hora=0):
        self.id_bicicleta = id_bicicleta
        self.tipo = tipo
        self.disponible = disponible
        self.precio_por_hora = precio_por_hora

    def __str__(self):
        estado = "✅ Disponible" if self.disponible else "❌ No disponible"
        return f"ID: {self.id_bicicleta} | Tipo: {self.tipo.ljust(10)} | Precio: ${self.precio_por_hora}/hr | Estado: {estado}"

    def cambiar_disponibilidad(self, disponible):
        self.disponible = disponible

    # --- Métodos de Clase para gestionar el inventario ---
    
    @classmethod
    def registrar(cls, tipo, precio_por_hora):
        id_bici = len(cls._inventario) + 1
        nueva_bici = cls(id_bici, tipo, precio_por_hora=precio_por_hora) 
        cls._inventario.append(nueva_bici)
        print(f"Bicicleta registrada: {nueva_bici}")
        return nueva_bici

    @classmethod
    def buscar(cls, id_bicicleta):
        for bici in cls._inventario:
            if bici.id_bicicleta == id_bicicleta:
                return bici
        return None

    @classmethod
    def mostrar_inventario(cls):
        print("\n--- Estado Actual de Bicicletas ---")
        if not cls._inventario:
            print("No hay bicicletas registradas.")
        else:
            for bici in cls._inventario:
                print(bici)
        print("---------------------------------")