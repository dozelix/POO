"""Formulario generico reutilizable para todas las pestanas.

Diseno: titulo/subtitulo, campos en grilla dentro de una tarjeta blanca,
boton primario de ancho completo y feedback inline (sin ventanas modales).
Contrato del callback (T-006): recibe {clave: texto}, devuelve el id creado
(o None) o lanza ValueError; el formulario limpia solo si tuvo exito.
"""

import tkinter as tk
from tkinter import ttk

from ui.theme import COLORS, ENTRY_FONT


class BaseForm(ttk.Frame):
    def __init__(
        self,
        master,
        fields,
        title,
        submit_callback,
        subtitle=None,
        columns=2,
        submit_text="Guardar registro",
    ):
        super().__init__(master, style="App.TFrame", padding=20)
        self.fields = fields
        self.title = title
        self.subtitle = subtitle
        self.columns = columns
        self.submit_text = submit_text
        self.submit_callback = submit_callback
        self.vars = {key: tk.StringVar() for key, _label in fields}
        self.entries = {}
        self._build_form()
        self.bind("<Visibility>", lambda _event: self.focus_first_entry())

    def _build_form(self):
        self.columnconfigure(0, weight=1)

        ttk.Label(self, text=self.title, style="Heading.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        if self.subtitle:
            ttk.Label(self, text=self.subtitle, style="Muted.TLabel").grid(
                row=1, column=0, sticky="w", pady=(3, 0)
            )
        ttk.Separator(self, orient="horizontal").grid(
            row=2, column=0, sticky="ew", pady=(12, 16)
        )

        card = ttk.Frame(self, style="Card.TFrame", padding=20)
        card.grid(row=3, column=0, sticky="ew")
        for col in range(self.columns):
            card.columnconfigure(col, weight=1)

        for index, (key, label) in enumerate(self.fields):
            row, col = divmod(index, self.columns)
            cell = ttk.Frame(card, style="Card.TFrame")
            cell.grid(
                row=row,
                column=col,
                sticky="nsew",
                padx=(0, 10) if col == 0 else (10, 0),
                pady=(0, 14),
            )
            cell.columnconfigure(0, weight=1)
            ttk.Label(cell, text=label, style="FieldLabel.TLabel").grid(
                row=0, column=0, sticky="w", pady=(0, 5)
            )
            entry = ttk.Entry(cell, textvariable=self.vars[key], font=ENTRY_FONT)
            entry.grid(row=1, column=0, sticky="ew")
            entry.bind("<Return>", lambda _event: self._submit())
            self.entries[key] = entry

        first_free_row = (len(self.fields) + self.columns - 1) // self.columns
        ttk.Button(
            card, text=self.submit_text, style="Accent.TButton", command=self._submit
        ).grid(
            row=first_free_row,
            column=0,
            columnspan=self.columns,
            sticky="ew",
            pady=(4, 0),
        )

        self.feedback = tk.Label(
            card,
            text="",
            anchor="w",
            justify="left",
            wraplength=680,
            bg=COLORS["card"],
            fg=COLORS["muted"],
            font=("DejaVu Sans", 9),
            padx=12,
            pady=9,
        )
        self.feedback.grid(
            row=first_free_row + 1,
            column=0,
            columnspan=self.columns,
            sticky="ew",
            pady=(12, 0),
        )

    def focus_first_entry(self):
        if self.entries:
            next(iter(self.entries.values())).focus_set()

    def _show_feedback(self, text, kind="info"):
        if kind == "success":
            bg, fg = COLORS["success_bg"], COLORS["success_fg"]
        elif kind == "error":
            bg, fg = COLORS["error_bg"], COLORS["error_fg"]
        else:
            bg, fg = COLORS["card"], COLORS["muted"]
        self.feedback.configure(text=text, bg=bg, fg=fg)

    def _submit(self):
        data = {key: var.get().strip() for key, var in self.vars.items()}
        self._show_feedback("")
        try:
            result = self.submit_callback(data)
        except Exception as error:
            self._show_feedback(f"Revisa los datos: {error}", "error")
            return
        self._clear()
        if isinstance(result, int):
            self._show_feedback(f"Registro guardado correctamente (ID: {result})", "success")
        else:
            self._show_feedback("Registro guardado correctamente", "success")

    def _clear(self):
        for var in self.vars.values():
            var.set("")
