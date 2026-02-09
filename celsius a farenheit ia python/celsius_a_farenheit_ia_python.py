# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import messagebox

KELVIN_OFFSET = 273.15

def c_to_f(c: float) -> float:
    return (c * 9.0 / 5.0) + 32.0

def c_to_k(c: float) -> float:
    return c + KELVIN_OFFSET

def f_to_c(f: float) -> float:
    return (f - 32.0) * 5.0 / 9.0

def k_to_c(k: float) -> float:
    return k - KELVIN_OFFSET

def parse_number(text: str) -> float:
    """Acepta punto o coma como separador decimal y lanza ValueError si no es válido."""
    if text is None:
        raise ValueError("Entrada vacía.")
    txt = text.strip().replace(",", ".")
    if txt == "":
        raise ValueError("Entrada vacía.")
    try:
        return float(txt)
    except ValueError:
        raise ValueError("Formato numérico inválido.")

class ConverterApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Actividad 03 - Conversor Temperatura")
        self.root.geometry("350x400")
        self.root.configure(bg="Pink")

        self.rbSeleccion = tk.StringVar(value="")

        self._build_ui()
        self._set_all_disabled()

        # Bind Enter to calculate
        self.root.bind("<Return>", lambda event: self.btn_calcular_click())

    def _build_ui(self):
        tk.Label(self.root, text="Temp. en Celsius:", font=("Segoe UI", 10, "bold")).pack(pady=(10, 0))
        self.tbCelsius = tk.Entry(self.root, width=18, justify="center")
        self.tbCelsius.pack()

        tk.Label(self.root, text="Temp. en Fahrenheit:", font=("Segoe UI", 10, "bold")).pack(pady=(10, 0))
        self.tbFahrenheit = tk.Entry(self.root, width=18, justify="center")
        self.tbFahrenheit.pack()

        tk.Label(self.root, text="Temp. en Kelvin:", font=("Segoe UI", 10, "bold")).pack(pady=(10, 0))
        self.tbKelvin = tk.Entry(self.root, width=18, justify="center")
        self.tbKelvin.pack()

        gb = tk.LabelFrame(self.root, text="Seleccione Temperatura de Entrada:", padx=12, pady=10)
        gb.pack(pady=(10, 5))

        rbKelvin = tk.Radiobutton(gb, text="Kelvin", value="Kelvin", variable=self.rbSeleccion, command=self.radioButton_Selected)
        rbKelvin.pack(anchor="w")

        rbFahrenheit = tk.Radiobutton(gb, text="Fahrenheit", value="Fahrenheit", variable=self.rbSeleccion, command=self.radioButton_Selected)
        rbFahrenheit.pack(anchor="w")

        rbCelsius = tk.Radiobutton(gb, text="Celsius", value="Celsius", variable=self.rbSeleccion, command=self.radioButton_Selected)
        rbCelsius.pack(anchor="w")

        self.btnCalcular = tk.Button(self.root, text="Calcular", width=12, bg="#7FCF00", command=self.btn_calcular_click, padx=6, pady=5)
        self.btnCalcular.pack(pady=(10, 4))

        self.btnLimpiar = tk.Button(self.root, text="Limpiar", width=12, bg="#FF3030", fg="white", command=self.btn_limpiar_click, padx=6, pady=5)
        self.btnLimpiar.pack()

    def _set_all_disabled(self):
        self.tbCelsius.config(state="disabled")
        self.tbFahrenheit.config(state="disabled")
        self.tbKelvin.config(state="disabled")

    def _set_states_for_selection(self, selection: str):
        if selection == "Celsius":
            self.tbCelsius.config(state="normal")
            self.tbFahrenheit.config(state="disabled")
            self.tbKelvin.config(state="disabled")
        elif selection == "Fahrenheit":
            self.tbCelsius.config(state="disabled")
            self.tbFahrenheit.config(state="normal")
            self.tbKelvin.config(state="disabled")
        elif selection == "Kelvin":
            self.tbCelsius.config(state="disabled")
            self.tbFahrenheit.config(state="disabled")
            self.tbKelvin.config(state="normal")
        else:
            self._set_all_disabled()

    def radioButton_Selected(self):
        sel = self.rbSeleccion.get()
        self.clear_fields()
        self._set_states_for_selection(sel)

    def clear_fields(self):
        # Always clear before inserting new values
        self.tbCelsius.config(state="normal")
        self.tbFahrenheit.config(state="normal")
        self.tbKelvin.config(state="normal")

        self.tbCelsius.delete(0, tk.END)
        self.tbFahrenheit.delete(0, tk.END)
        self.tbKelvin.delete(0, tk.END)

    def btn_calcular_click(self):
        sel = self.rbSeleccion.get()
        try:
            if sel == "Celsius":
                raw = self.tbCelsius.get()
                celsius = parse_number(raw)
                fahrenheit = c_to_f(celsius)
                kelvin = c_to_k(celsius)

            elif sel == "Fahrenheit":
                raw = self.tbFahrenheit.get()
                fahrenheit = parse_number(raw)
                celsius = f_to_c(fahrenheit)
                kelvin = c_to_k(celsius)

            elif sel == "Kelvin":
                raw = self.tbKelvin.get()
                kelvin = parse_number(raw)
                if kelvin < 0:
                    raise ValueError("Kelvin no puede ser negativo.")
                celsius = k_to_c(kelvin)
                fahrenheit = c_to_f(celsius)

            else:
                messagebox.showwarning("Temperatura Seleccionada", "Seleccione una temperatura de entrada (Kelvin / Fahrenheit / Celsius).")
                return

            # Mostrar resultados (limpiar antes)
            self.clear_fields()

            # Mostrar con 2 decimales
            self.tbCelsius.insert(0, f"{celsius:.2f}")
            self.tbFahrenheit.insert(0, f"{fahrenheit:.2f}")
            self.tbKelvin.insert(0, f"{kelvin:.2f}")

            # Después de calcular, dejar solo el campo de entrada seleccionado como editable
            self._set_states_for_selection(sel)

        except ValueError as ex:
            messagebox.showerror("Error", f"Ingrese un número válido: {ex}")

    def btn_limpiar_click(self):
        self.clear_fields()
        self._set_all_disabled()
        self.rbSeleccion.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = ConverterApp(root)
    root.mainloop()