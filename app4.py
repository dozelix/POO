import tkinter as tk
from tkinter import messagebox, ttk
from turtle import title
from dominio.empleado import empleado
import tkinter as tk
from tkinter import messagebox, ttk
from dominio.empleado import empleado
from dominio.administrador import administrador
from dominio.registro_de_tiempo import registro_tiempo
from dominio.informe import informe
from dominio.proyecto import proyecto
from dominio.departamento import departamento
from datos.repositorio import repositorio
import sqlite3
import re
from datetime import datetime

from servicios.empleados_service import empleados_service
from servicios.departamento_service import departamento_service
from servicios.proyecto_service import proyecto_service
from servicios.informe_service import informe_service
from servicios.registro_tiempo_service import registro_tiempo_service
from utilidades.validaciones import validar_nombre, validar_correo


class empleados_view(ttk.Frame):
    def __init__(self, master, empleados_service):
        super().__init__(master, padding=12)
        self.empleados_service = empleados_service
        self._build_form()

    def _build_form(self):
        self.var_nombre = tk.StringVar()
        self.var_direccion = tk.StringVar()
        self.var_telefono = tk.StringVar()
        self.var_correo = tk.StringVar()
        self.var_fecha = tk.StringVar()
        self.var_salario = tk.StringVar()
        self.var_departamento = tk.StringVar()

        ttk.Label(self, text="Nombre").grid(row=0, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.var_nombre).grid(row=0, column=1)

        ttk.Label(self, text="Dirección").grid(row=1, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.var_direccion).grid(row=1, column=1)

        ttk.Label(self, text="Teléfono").grid(row=2, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.var_telefono).grid(row=2, column=1)

        ttk.Label(self, text="Correo").grid(row=3, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.var_correo).grid(row=3, column=1)

        ttk.Label(self, text="Fecha Inicio (YYYY-MM-DD)").grid(row=4, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.var_fecha).grid(row=4, column=1)

        ttk.Label(self, text="Salario").grid(row=5, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.var_salario).grid(row=5, column=1)

        ttk.Label(self, text="ID Departamento").grid(row=6, column=0, sticky="w")
        ttk.Entry(self, textvariable=self.var_departamento).grid(row=6, column=1)

        ttk.Button(self, text="Guardar Empleado", command=self._guardar).grid(row=7, column=0, columnspan=2, pady=10)

    def _guardar(self):
        try:
            # Recolectar datos del formulario - esta es la única responsabilidad de la vista
            nombre = self.var_nombre.get().strip()
            correo = self.var_correo.get().strip()
            direccion = self.var_direccion.get().strip()
            telefono = self.var_telefono.get().strip()
            fecha = self.var_fecha.get().strip()
            salario_str = self.var_salario.get().strip()
            departamento_str = self.var_departamento.get().strip()
            edad = 18  # Valor por defecto
            
            # Delegar la validación y creación al servicio
            emp_id = self.empleados_service.agregar_empleado(
                nombre,
                correo,
                edad,
                direccion,
                telefono,
                fecha,
                salario_str,  # El servicio se encarga de la conversión y validación
                departamento_str  # El servicio se encarga de la conversión y validación
            )
            
            # Limpiar formulario solo si se guardó exitosamente
            self.var_nombre.set("")
            self.var_correo.set("")
            self.var_direccion.set("")
            self.var_telefono.set("")
            self.var_fecha.set("")
            self.var_salario.set("")
            self.var_departamento.set("")
            
            messagebox.showinfo("Éxito", f"Empleado agregado con ID: {emp_id}")
            
        except Exception as e:
            messagebox.showerror("Error", str(e))


# --- BaseForm ---
class base_form(ttk.Frame):
    def __init__(self, master, fields, title, submit_callback):
        super().__init__(master, padding=12)
        self.fields = fields
        self.title = title
        self.vars = {field: tk.StringVar() for field in fields}
        self.submit_callback = submit_callback
        self._build_form()

    def _build_form(self):
        ttk.Label(self, text=self.title, font=("Arial", 12, "bold")).grid(row=0, column=0, columnspan=2, pady=5)
        for i, field in enumerate(self.fields):
            ttk.Label(self, text=field).grid(row=i+1, column=0, sticky="w")
            ttk.Entry(self, textvariable=self.vars[field]).grid(row=i+1, column=1)
        ttk.Button(self, text="Guardar", command=self._submit).grid(row=len(self.fields)+1, column=0, columnspan=2, pady=10)

    def _submit(self):
        try:
            data = {key: var.get() for key, var in self.vars.items()}
            result = self.submit_callback(data)
            
            if result is True:
                messagebox.showinfo("Éxito", "Registro guardado correctamente")
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

    def _limpiar(self):
        for var in self.vars.values():
            var.set("")
        if 'ID' in self.vars:
            self.vars['ID'].set("0")


# Instanciar servicios
empleados_service = empleados_service()
departamento_service = departamento_service()
proyecto_service = proyecto_service()
informe_service = informe_service()
registro_tiempo_service = registro_tiempo_service()


def guardar_departamento(data):
    try:
        departamento_service.agregar_departamento(
            data.get('Nombre', ''),
            data.get('Gerente ID', 0)
        )
        return True
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return False


def guardar_proyecto(data):
    try:
        proyecto_service.agregar_proyecto(
            data.get('Nombre', ''),
            data.get('Descripción', ''),
            data.get('Fecha Inicio', '')
        )
        return True
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return False


def guardar_informe(data):
    try:
        informe_service.agregar_informe(
            data.get('Tipo', ''),
            data.get('Fecha', ''),
            data.get('Contenido', ''),
            data.get('Administrador ID', 0)
        )
        return True
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return False


def guardar_registro_tiempo(data):
    try:
        registro_tiempo_service.agregar_registro(
            data.get('Fecha', ''),
            data.get('Horas', ''),
            data.get('Descripción', ''),
            data.get('Empleado ID', 0),
            data.get('Proyecto ID', 0)
        )
        return True
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return False


def guardar_administrador(data):
    try:
        validar_nombre(data.get('Nombre', ''))
        validar_correo(data.get('Correo', ''))
        repo = repositorio()
        admin_id = repo.db_agregar_administrador(data.get('Nombre', ''), data.get('Correo', ''))
        messagebox.showinfo("Éxito", f"Administrador agregado con ID: {admin_id}")
        return True
    except Exception as e:
        messagebox.showerror("Error", str(e))
        return False


def main():
    root = tk.Tk()
    root.title("Gestión de Empleados")
    root.geometry("850x450")

    nb = ttk.Notebook(root)
    nb.pack(fill='both', expand=True)

    # Añadir pestañas
    nb.add(empleados_view(nb, empleados_service), text="Gestión de Empleados")
    nb.add(base_form(nb, ['Nombre', 'Gerente ID'], "Departamento", guardar_departamento), text="Departamento")
    nb.add(base_form(nb, ['Nombre', 'Descripción', 'Fecha Inicio'], "Proyecto", guardar_proyecto), text="Proyecto")
    nb.add(base_form(nb, ['Tipo', 'Fecha', 'Contenido', 'Administrador ID'], "Informe", guardar_informe), text="Informe")
    nb.add(base_form(nb, ['Fecha', 'Horas', 'Descripción', 'Empleado ID', 'Proyecto ID'], "Registro de Tiempo", guardar_registro_tiempo), text="Registro Tiempo")
    nb.add(base_form(nb, ['Nombre', 'Correo'], "Administrador", guardar_administrador), text="Administrador")

    root.mainloop()


if __name__ == '__main__':
    main()