"""Permite correr los tests sin MySQL instalado: si falta el driver,
se inyecta un stub minimo (los tests usan repos/fakes, nunca la BD real)."""

import sys
import types

try:
    import mysql.connector  # noqa: F401
except ImportError:
    mysql_pkg = types.ModuleType("mysql")
    connector = types.ModuleType("mysql.connector")

    class DBError(Exception):
        pass

    connector.Error = DBError
    connector.connect = lambda **kwargs: None
    mysql_pkg.connector = connector
    sys.modules["mysql"] = mysql_pkg
    sys.modules["mysql.connector"] = connector
