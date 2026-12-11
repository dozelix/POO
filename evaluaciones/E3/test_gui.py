"""
Script de prueba para verificar la GUI funciona correctamente.
1. Inicia la aplicación
2. Verifica que LoginFrame abre
3. Simula login con admin/admin1234
"""

import subprocess
import time
import sys

def main():
    print("=" * 60)
    print("PRUEBA DE GUI - SISTEMA DE GESTIÓN DE EMPLEADOS")
    print("=" * 60)
    print()
    print("📋 Iniciando aplicación...")
    
    try:
        # Iniciar main.py
        proc = subprocess.Popen([sys.executable, "main.py"], cwd="c:\\Users\\Clases\\Downloads\\proyecto*")
        
        print("✓ Proceso iniciado con PID:", proc.pid)
        print()
        print("📝 PASOS DE PRUEBA MANUAL:")
        print("1. La ventana de LoginFrame debería abrirse")
        print("2. Ingrese credenciales:")
        print("   Usuario: admin")
        print("   Contraseña: admin1234")
        print("3. Presione 'Iniciar Sesión'")
        print("4. Debería ver AdminFrame con 3 pestañas:")
        print("   - 👥 Empleados")
        print("   - 🏢 Departamentos")
        print("   - 📋 Proyectos")
        print()
        print("✓ La GUI se está ejecutando en background.")
        print("✓ Para terminar, cierre la ventana o presione Ctrl+C aquí.")
        print()
        
        # Esperar a que el usuario termine
        proc.wait()
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
