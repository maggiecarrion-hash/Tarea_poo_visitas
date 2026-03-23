import tkinter as tk
from tkinter import ttk, messagebox
from modelos.visitante import Visitante

class AppVisitas(tk.Tk):
    def __init__(self, servicio):
        super().__init__()
        self.servicio = servicio
        self.title("Sistema de Gestión de Visitantes")
        self.geometry("650x450")

        # Variables para los campos
        self.var_cedula = tk.StringVar()
        self.var_nombre = tk.StringVar()
        self.var_motivo = tk.StringVar()

        self._configurar_ui()
        self._refrescar_tabla()

    def _configurar_ui(self):
        # Título
        tk.Label(self, text="Registro de Visitas", font=("Arial", 16, "bold")).pack(pady=10)

        # Formulario
        frame = tk.Frame(self)
        frame.pack(pady=10)

        tk.Label(frame, text="Cédula:").grid(row=0, column=0, padx=5, pady=5)
        tk.Entry(frame, textvariable=self.var_cedula).grid(row=0, column=1)

        tk.Label(frame, text="Nombre:").grid(row=1, column=0, padx=5, pady=5)
        tk.Entry(frame, textvariable=self.var_nombre, width=30).grid(row=1, column=1)

        tk.Label(frame, text="Motivo:").grid(row=2, column=0, padx=5, pady=5)
        tk.Entry(frame, textvariable=self.var_motivo, width=30).grid(row=2, column=1)

        # Botones
        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Registrar", command=self._guardar, bg="#28a745", fg="white", width=10).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Eliminar", command=self._borrar, bg="#dc3545", fg="white", width=10).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Limpiar", command=self._limpiar).pack(side="left", padx=5)

        # Tabla
        self.tabla = ttk.Treeview(self, columns=("CI", "Nombre", "Motivo"), show="headings")
        self.tabla.heading("CI", text="Cédula")
        self.tabla.heading("Nombre", text="Nombre Completo")
        self.tabla.heading("Motivo", text="Motivo de Visita")
        self.tabla.column("CI", width=100)
        self.tabla.column("Nombre", width=200)
        self.tabla.column("Motivo", width=200)
        self.tabla.pack(fill="both", expand=True, padx=20, pady=10)

    def _guardar(self):
        c, n, m = self.var_cedula.get(), self.var_nombre.get(), self.var_motivo.get()
        if not c or not n or not m:
            messagebox.showwarning("Campos vacíos", "Por favor llene todos los datos.")
            return
        
        visitante = Visitante(c, n, m)
        exito, msg = self.servicio.registrar_visitante(visitante)
        
        if exito:
            messagebox.showinfo("Éxito", msg)
            self._limpiar()
            self._refrescar_tabla()
        else:
            messagebox.showerror("Error", msg)

    def _borrar(self):
        item = self.tabla.selection()
        if not item:
            messagebox.showwarning("Selección", "Seleccione un registro para eliminar.")
            return
        
        cedula = self.tabla.item(item)['values'][0]
        if self.servicio.eliminar_visitante(str(cedula)):
            messagebox.showinfo("Eliminado", "Se eliminó el registro.")
            self._refrescar_tabla()

    def _refrescar_tabla(self):
        for i in self.tabla.get_children():
            self.tabla.delete(i)
        for v in self.servicio.obtener_todos():
            self.tabla.insert("", "end", values=(v.cedula, v.nombre, v.motivo))

    def _limpiar(self):
        self.var_cedula.set("")
        self.var_nombre.set("")
        self.var_motivo.set("")