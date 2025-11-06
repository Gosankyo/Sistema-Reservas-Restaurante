from dataclasses import dataclass

@dataclass
class Notificacion:
    tipo: str
    mensaje: str
    destino: str

    def enviar(self):
        # In this simple demo we just return a message string.
        return f"Enviada {self.tipo} a {self.destino}: {self.mensaje}"
