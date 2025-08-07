from datetime import datetime
from bicicleta import Bicicleta
class HorasError(Exception):
    """Excepción para cuando una reserva excede el máximo de 10 horas."""
    pass
class Reserva:
    _reservas = []
    def __init__(self, id_reserva, id_bicicleta, fecha_inicio, fecha_fin, rut_usuario):
        self.id_reserva = id_reserva
        self.id_bicicleta= id_bicicleta
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.rut_usuario = rut_usuario

    def __str__(self):
        return f"ID Reserva: {self.id_reserva}, ID Bicicleta: {self.id_bicicleta}, Fecha Inicio: {self.fecha_inicio}, Fecha Fin: {self.fecha_fin}, RUT Usuario: {self.rut_usuario}" 
    def calcular_valor_reserva(self):
        try:
            if self.fecha_fin <= self.fecha_inicio:
                raise ValueError("La fecha de fin debe ser posterior a la fecha de inicio.")
            if self.fecha_inicio < datetime.now():
                raise ValueError("La fecha de inicio no puede ser en el pasado.")
            if not isinstance(self.id_bicicleta, Bicicleta):
                raise ValueError("El ID de bicicleta debe ser una instancia de Bicicleta.")
            
            horas = (self.fecha_fin - self.fecha_inicio).total_seconds() / 3600

            if horas <= 0:
                raise HorasError("La duración de la reserva debe ser mayor a cero horas.")
            if horas > 10:
                raise HorasError("La reserva no puede exceder las 10 horas.")
            valor_total = self.id_bicicleta.precio_por_hora * horas
            print(f"Valor total de la reserva: ${valor_total}")        
            return self
        except ValueError as e:
            print(f"Error al calcular el valor de la reserva: {e}")
        except HorasError as e:
            print(f"Error cantidad de horas: {e}")
        finally: # This block will always execute
            print("Cálculo de valor de reserva finalizado.")
        return self

    @classmethod
    def crear_reserva(cls, id_bicicleta, fecha_inicio, fecha_fin, rut_usuario):
        if not isinstance(id_bicicleta, Bicicleta):
            raise ValueError("El ID de bicicleta debe ser una instancia de Bicicleta.")
        return cls(len(cls._reservas) + 1, id_bicicleta, fecha_inicio, fecha_fin, rut_usuario)


