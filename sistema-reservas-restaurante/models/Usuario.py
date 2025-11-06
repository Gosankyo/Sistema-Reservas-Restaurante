from dataclasses import dataclass, field
from typing import List

@dataclass
class Usuario:
    id: int
    nombre: str
    email: str
    telefono: str
    rol: str = "cliente"

    def autenticar(self, password: str) -> bool:
        # Dummy auth (no passwords stored in this simple demo)
        return True

    def actualizar_perfil(self, nombre: str = None, email: str = None, telefono: str = None):
        if nombre: self.nombre = nombre
        if email: self.email = email
        if telefono: self.telefono = telefono

@dataclass
class Cliente(Usuario):
    historial_reservas: List[int] = field(default_factory=list)

    def crear_reserva_ref(self, reserva_id: int):
        self.historial_reservas.append(reserva_id)

@dataclass
class Administrador(Usuario):
    pass

@dataclass
class Camarero(Usuario):
    pass
