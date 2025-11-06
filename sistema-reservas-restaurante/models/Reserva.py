from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

@dataclass
class Reserva:
    id_reserva: int
    cliente_id: int
    mesa_id: Optional[int]
    fecha_hora: datetime
    num_comensales: int
    estado: str = 'pendiente'  # pendiente, confirmada, completada, cancelada, no-show
    notas: str = ''

    def confirmar(self): self.estado = 'confirmada'
    def cancelar(self): self.estado = 'cancelada'
    def completar(self): self.estado = 'completada'
    def marcar_no_show(self): self.estado = 'no-show'
