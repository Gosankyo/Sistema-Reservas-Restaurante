from dataclasses import dataclass

@dataclass
class Mesa:
    id_mesa: int
    capacidad: int
    zona: str = 'interior'
    estado: str = 'disponible'  # disponible, ocupada, reservada, fuera_servicio
    numero: int = 0

    def cambiar_estado(self, nuevo_estado: str):
        self.estado = nuevo_estado

    def verificar_disponibilidad(self) -> bool:
        return self.estado == 'disponible'
