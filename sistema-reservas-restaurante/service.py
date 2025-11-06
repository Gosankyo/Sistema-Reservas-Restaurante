from datetime import datetime, time
from typing import List, Optional
from models.Usuario import Cliente, Administrador, Camarero, Usuario
from models.Mesa import Mesa
from models.Reserva import Reserva
from models.Notificacion import Notificacion
from models.Restaurante import Restaurante
from models.Turno import Turno

class ServicioReservas:
    def __init__(self):
        self._usuarios = {}
        self._mesas = {}
        self._reservas = {}
        self._restaurante = Restaurante('Mi Restaurante', 'Calle Falsa 123', '600000000', capacidad=50)
        self._turnos = []
        self._next_user_id = 1
        self._next_mesa_id = 1
        self._next_reserva_id = 1

        # crear turnos por defecto
        self._turnos.append(Turno('comida', time(13,0), time(16,0)))
        self._turnos.append(Turno('cena', time(20,0), time(23,0)))

    # Usuarios
    def crear_usuario(self, nombre: str, email: str, telefono: str, rol: str='cliente') -> Usuario:
        uid = self._next_user_id; self._next_user_id += 1
        if rol == 'cliente':
            u = Cliente(uid, nombre, email, telefono, rol)
        elif rol == 'administrador':
            u = Administrador(uid, nombre, email, telefono, rol)
        elif rol == 'camarero':
            u = Camarero(uid, nombre, email, telefono, rol)
        else:
            u = Usuario(uid, nombre, email, telefono, rol)
        self._usuarios[uid] = u
        return u

    def obtener_usuario(self, user_id:int):
        return self._usuarios.get(user_id)

    # Mesas
    def agregar_mesa(self, capacidad:int, zona:str='interior', numero:int=0) -> Mesa:
        mid = self._next_mesa_id; self._next_mesa_id += 1
        m = Mesa(mid, capacidad, zona, 'disponible', numero)
        self._mesas[mid] = m
        return m

    def listar_mesas_disponibles(self, num_comensales:int) -> List[Mesa]:
        return [m for m in self._mesas.values() if m.capacidad >= num_comensales and m.estado == 'disponible']

    # Reservas
    def crear_reserva(self, cliente_id:int, fecha_hora:datetime, num_comensales:int, notas:str='') -> Reserva:
        # validar cliente
        if cliente_id not in self._usuarios:
            raise ValueError('Cliente no existe')

        # verificar turno
        hora = fecha_hora.time()
        turno_valido = any(t.es_valido_para(hora) for t in self._turnos)
        if not turno_valido:
            raise ValueError('No existe turno para la hora solicitada')

        disponibles = self.listar_mesas_disponibles(num_comensales)
        if not disponibles:
            raise Exception('MesaNoDisponible')

        # asignar primera mesa adecuada
        mesa = disponibles[0]
        mesa.cambiar_estado('reservada')

        rid = self._next_reserva_id; self._next_reserva_id += 1
        reserva = Reserva(rid, cliente_id, mesa.id_mesa, fecha_hora, num_comensales, 'confirmada', notas)
        self._reservas[rid] = reserva

        # registrar en historial del cliente si es Cliente
        user = self._usuarios[cliente_id]
        if isinstance(user, Cliente):
            user.crear_reserva_ref(rid)

        # enviar notificacion (simulada)
        notif = Notificacion('confirmacion', f'Reserva {rid} confirmada para {fecha_hora}', user.email)
        notif.enviar()

        return reserva

    def cancelar_reserva(self, reserva_id:int) -> Reserva:
        if reserva_id not in self._reservas:
            raise ValueError('Reserva no encontrada')
        r = self._reservas[reserva_id]
        r.cancelar()
        # liberar mesa si existe
        if r.mesa_id and r.mesa_id in self._mesas:
            self._mesas[r.mesa_id].cambiar_estado('disponible')
        # notificar
        user = self._usuarios.get(r.cliente_id)
        if user:
            Notificacion('cancelacion', f'Reserva {reserva_id} cancelada', user.email).enviar()
        return r

    def modificar_reserva(self, reserva_id:int, nueva_fecha:Optional[datetime]=None, nuevo_num_comensales:Optional[int]=None) -> Reserva:
        if reserva_id not in self._reservas:
            raise ValueError('Reserva no encontrada')
        r = self._reservas[reserva_id]
        # si cambia numero de comensales, verificar mesa
        if nuevo_num_comensales and nuevo_num_comensales != r.num_comensales:
            # liberar mesa anterior
            if r.mesa_id and r.mesa_id in self._mesas:
                self._mesas[r.mesa_id].cambiar_estado('disponible')
            disponibles = self.listar_mesas_disponibles(nuevo_num_comensales)
            if not disponibles:
                raise Exception('NoDisponibilidad')
            nueva_mesa = disponibles[0]
            nueva_mesa.cambiar_estado('reservada')
            r.mesa_id = nueva_mesa.id_mesa
            r.num_comensales = nuevo_num_comensales
        if nueva_fecha:
            r.fecha_hora = nueva_fecha
        # notificar cambio
        user = self._usuarios.get(r.cliente_id)
        if user:
            Notificacion('modificacion', f'Reserva {reserva_id} modificada', user.email).enviar()
        return r

    def listar_reservas(self):
        return list(self._reservas.values())

    def obtener_reserva(self, reserva_id:int):
        return self._reservas.get(reserva_id)
