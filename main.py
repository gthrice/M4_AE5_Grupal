from bicicleta import Bicicleta
from reserva import Reserva
from datetime import datetime, timedelta


bici1 = Bicicleta(1, "Montaña", True, 1000)
bici2 = Bicicleta(2, "Ruta", True, 1200)
bici3 = Bicicleta(3, "Híbrida", True, 1100)

reserva1 = Reserva(1, bici1, datetime.now(), datetime.now() + timedelta(hours=2), "12345678-9")

print(bici1.mostrar_bicicletas(),"\n",bici2.mostrar_bicicletas())
