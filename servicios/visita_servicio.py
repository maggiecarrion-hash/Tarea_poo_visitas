class VisitaServicio:
    def __init__(self):
        self._visitantes = []

    def registrar_visitante(self, visitante):
        for v in self._visitantes:
            if v.cedula == visitante.cedula:
                return False, f"La cédula {visitante.cedula} ya existe."
        
        self._visitantes.append(visitante)
        return True, "Visitante registrado correctamente."

    def obtener_todos(self):
        return self._visitantes

    def eliminar_visitante(self, cedula):
        for v in self._visitantes:
            if v.cedula == cedula:
                self._visitantes.remove(v)
                return True
        return False

    def obtener_visitante(self, cedula):
        for v in self._visitantes:
            if v.cedula == cedula:
                return v
        return None

    def actualizar_visitante(self, cedula, visitante_actualizado):
        for i, v in enumerate(self._visitantes):
            if v.cedula == cedula:
                self._visitantes[i] = visitante_actualizado
                return True
        return False

    def contar_visitantes(self):
        return len(self._visitantes)