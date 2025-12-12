from dominio.persona import persona

class administrador(persona):
    def __init__(self, nombre, correo, edad):
        super().__init__(nombre, correo, edad)

    def calcular_bono(self):
        return 500000.00
    # aqui se aplica polimorfismo, ya que el metodo calcular_bono es diferente al de empleado.py