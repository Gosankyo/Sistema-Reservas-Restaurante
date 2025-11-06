from dataclasses import dataclass, field
from typing import List

@dataclass
class Restaurante:
    nombre: str
    direccion: str
    telefono: str
    capacidad: int = 0
    zonas: List[str] = field(default_factory=lambda: ['interior', 'terraza', 'privado'])

    def obtener_estadisticas(self):
        # Placeholder: in a full app, would compute ocupacion, ingresos, etc.
        return {'capacidad': self.capacidad, 'zonas': self.zonas}
