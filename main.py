from bicicleta import Bicicleta
from reserva import Reserva
from datetime import datetime



bici1 = Bicicleta(1, "Montaña", True, 1000)
bici2 = Bicicleta(2, "Ruta", True, 1200)
bici3 = Bicicleta(3, "Híbrida", True, 1100)

reserva1 = Reserva.crear_reserva(bici1, datetime(2025, 10, 1, 10), datetime(2025, 10, 1, 12), "12345678-9")
reserva1.calcular_valor_reserva()
bici1.cambiar_disponibilidad(False)
print(reserva1)

reserva2 = Reserva.crear_reserva(bici2, datetime(2025, 8, 2, 9), datetime(2025, 10, 2, 11), "98765432-1")
reserva2.calcular_valor_reserva()

reserva3 = Reserva.crear_reserva(bici3, datetime(2025, 9, 1, 8), datetime(2025, 9, 11, 10), "11223344-5")
reserva3.calcular_valor_reserva()