from dataclasses import dataclass
from datetime import time

@dataclass
class Turno:
    tipo: str  # 'comida' or 'cena'
    hora_inicio: time
    hora_fin: time
    duracion_promedio_min: int = 90

    def es_valido_para(self, hora) -> bool:
        return self.hora_inicio <= hora < self.hora_fin
