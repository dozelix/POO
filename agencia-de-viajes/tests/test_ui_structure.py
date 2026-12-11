"""Estructura de la UI tras el split (T-011): los modulos importan y PAGES
registra las 4 paginas. No crea ventanas (eso requiere display)."""

import ui.app_window as app_window
from ui.admin_dashboard import AdminDashboard
from ui.client_dashboard import ClientDashboard
from ui.login_page import LoginPage
from ui.register_page import RegisterPage
from ui.theme import PRIMARY_COLOR


def test_shim_app_sigue_expuesto():
    from ui.tkinter_app import App

    assert App is app_window.App


def test_pages_registra_las_cuatro_paginas():
    assert dict(app_window.PAGES) == {
        "login": LoginPage,
        "register": RegisterPage,
        "client": ClientDashboard,
        "admin": AdminDashboard,
    }


def test_tema_centralizado():
    assert PRIMARY_COLOR == "#4A90E2"
