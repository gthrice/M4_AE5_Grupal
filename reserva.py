class Reserva:
    def __init__(self, id_reserva, id_bicicleta, fecha_inicio, fecha_fin, rut_usuario):
        self.id_reserva = id_reserva
        self.id_bicicleta= id_bicicleta
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.rut_usuario = rut_usuario


    def __str__(self):
        return f"ID Reserva: {self.id_reserva}, ID Bicicleta: {self.id_bicicleta}, Fecha Inicio: {self.fecha_inicio}, Fecha Fin: {self.fecha_fin}, RUT Usuario: {self.rut_usuario}" 
    def registrar_reserva(self):
        reservas = [] # Lista para almacenar las reservas
        reserva_nueva = Reserva(self.id_reserva, self.id_bicicleta, self.fecha_inicio, self.fecha_fin,self.rut_usuario)
        reservas.append(reserva_nueva)
        return reservas
    def mostrar_reservas(self, reservas):
        for res in reservas:
            print(res)

    def calcular_valor_reserva(self):
        horas = (self.fecha_fin - self.fecha_inicio).total_seconds() / 3600
        return self.id_bicicleta.precio * horas

    def pagar_reserva(self):
        print ("Reserva pagada {self.id_reserva} por el usuario {self.rut_usuario}")
    
    def cancelar_reserva(self):
        print ("Reserva cancelada {self.id_reserva} por el usuario {self.rut_usuario}")



