"""Datos demo y config (T-014): puros, sin MySQL ni red."""

import config
from seed_data import DEPARTMENTS, DEMO_EMPLOYEES, DEMO_PROJECTS


def test_seed_data_coherente():
    usernames = [u for u, _pwd, _rol, _dept in DEMO_EMPLOYEES]
    assert len(usernames) == len(set(usernames)) == 10
    assert [d for _u, _p, _r, d in DEMO_EMPLOYEES]  # no vacio
    for _u, _p, _r, dept in DEMO_EMPLOYEES:
        assert dept in DEPARTMENTS
    for username, _title, _desc, _due, _status in DEMO_PROJECTS:
        assert username in usernames
    roles = {rol for _u, _p, rol, _d in DEMO_EMPLOYEES}
    assert roles == {"admin", "employee"}


def test_get_env_trata_vacio_como_ausente(monkeypatch):
    monkeypatch.setenv("MYSQL_HOST", "")
    assert config.get_env("MYSQL_HOST", "localhost") == "localhost"
    monkeypatch.setenv("MYSQL_HOST", "db.local")
    assert config.get_env("MYSQL_HOST", "localhost") == "db.local"
    monkeypatch.delenv("MYSQL_HOST", raising=False)
    assert config.get_env("MYSQL_HOST", "localhost") == "localhost"
