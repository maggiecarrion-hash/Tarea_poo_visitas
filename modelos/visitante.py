class Visitante:
    def __init__(self, cedula, nombre, motivo):
        self.cedula = cedula
        self.nombre = nombre
        self.motivo = motivo
    
    def __str__(self):
        return f"Visitante(cedula={self.cedula}, nombre={self.nombre}, motivo={self.motivo})"
    
    def __repr__(self):
        return self.__str__()