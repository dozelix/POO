"""Entry point: python3 app.py"""

try:
    from ui.main_window import main
except ImportError as error:
    # Sin Tkinter no hay UI; los tests de dominio/servicios no importan app.py.
    raise SystemExit(
        "Tkinter no esta disponible en este Python. Instalalo con el paquete "
        "tk de tu distribucion (ej. python3-tk) y vuelve a intentar."
    ) from error

if __name__ == "__main__":
    main()
