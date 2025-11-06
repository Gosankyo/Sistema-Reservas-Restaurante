from service import ServicioReservas
from datetime import datetime, timedelta

def demo():
    s = ServicioReservas()

    # crear usuarios
    cliente = s.crear_usuario('Ana', 'ana@example.com', '600111222', 'cliente')
    admin = s.crear_usuario('Admin', 'admin@example.com', '600999888', 'administrador')
    camarero = s.crear_usuario('Juan', 'juan@example.com', '600333444', 'camarero')
    print('Usuarios creados:', cliente, admin, camarero)

    # agregar mesas
    s.agregar_mesa(2, 'interior', numero=1)
    s.agregar_mesa(4, 'interior', numero=2)
    s.agregar_mesa(6, 'terraza', numero=3)
    print('Mesas añadidas.')

    # crear reserva (hora dentro de turno comida: 13:30 today)
    fecha = datetime.now().replace(hour=13, minute=30, second=0, microsecond=0)
    reserva = s.crear_reserva(cliente.id, fecha, 2, notas='Cumpleaños')
    print('Reserva creada:', reserva)

    # listar reservas
    print('Reservas actuales:')
    for r in s.listar_reservas():
        print(' -', r)

    # modificar reserva: cambiar comensales a 4 (asigna otra mesa)
    try:
        r2 = s.modificar_reserva(reserva.id_reserva, nuevo_num_comensales=4)
        print('Reserva modificada:', r2)
    except Exception as e:
        print('Error al modificar reserva:', e)

    # cancelar reserva
    c = s.cancelar_reserva(reserva.id_reserva)
    print('Reserva cancelada:', c)

if __name__ == '__main__':
    demo()
