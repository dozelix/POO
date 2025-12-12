class persona:
    def __init__(self, nombre, correo, edad):
        self._nombre = nombre
        self._correo = correo
        self.edad = edad

    @property
    def edad(self):
        return self._edad

    @edad.setter
    def edad(self, valor):
        if valor < 18:
            raise ValueError("No puede ser menor de edad")
        self._edad = valor

    def mostrar_info(self):
        """Retorna una representación básica de la persona.

        Esto permite que las subclases llamen super().mostrar_info() sin error.
        """
        return f"Nombre: {self._nombre}, Correo: {self._correo}, Edad: {self._edad}"