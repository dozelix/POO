from dominio.persona import persona

class empleado(persona):
    def __init__(self, nombre, correo, edad, direccion, telefono, fecha_inicio, salario:float, departamento_id):
        super().__init__(nombre, correo, edad)
        self.direccion = direccion
        self.telefono = telefono
        self.fecha_inicio = fecha_inicio
        self.departamento_id = departamento_id
        self.salario = salario

    @property
    def salario(self):
        return self._salario

    @salario.setter
    def salario(self, valor):
        # 1. Verificar si el valor es None (ausencia de dato)
        if valor is None:
            raise ValueError("El salario no puede ser un valor nulo.")

        try:
            valor_numerico = float(valor)
        except (TypeError, ValueError):
            # Maneja casos donde se pase una cadena que no es None ni un número
            raise TypeError("El salario debe ser un número válido.")
            
        if valor_numerico < 0:
            raise ValueError("El salario no puede ser negativo.")

        # 3. Asignar el valor (usando el valor convertido)
        self._salario = valor_numerico

    def calcular_bono(self):
        return self._salario * 0.10

    def mostrar_info_completa(self):
        info_persona = super().mostrar_info()
        return (f"{info_persona}, Dirección: {self.direccion}, Teléfono: {self.telefono}, "
                f"Salario: ${self._salario}, Depto ID: {self.departamento_id}")