import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
import re

class EstructuraDatosAfiliado:
    def __init__(self, tipo_id, numero_id, nombre, ingresos, servicio, modalidad, fecha_afiliacion):
        self.tipo_id = tipo_id
        self.numero_id = numero_id
        self.nombre = nombre
        self.ingresos = ingresos
        self.servicio = servicio
        self.modalidad = modalidad
        self.fecha_afiliacion = fecha_afiliacion
        self.tarifa = self.calcular_tarifa()

    def calcular_tarifa(self):
        tarifa = 0

        if self.modalidad == "Empleado":
            if 1_000_000 <= self.ingresos <= 2_000_000:
                tarifa = 45_000
            elif 2_000_000 < self.ingresos <= 3_000_000:
                tarifa = 60_000
            elif 3_000_000 < self.ingresos <= 4_000_000:
                tarifa = 75_000
            elif 4_000_000 < self.ingresos <= 5_000_000:
                tarifa = 90_000
            else:
                tarifa = 150_000

        elif self.modalidad == "Independiente":
            if 1_000_000 <= self.ingresos <= 2_000_000:
                tarifa = 10_000
            elif 2_000_000 < self.ingresos <= 3_000_000:
                tarifa = 20_000
            elif 3_000_000 < self.ingresos <= 4_000_000:
                tarifa = 30_000
            elif 4_000_000 < self.ingresos <= 5_000_000:
                tarifa = 40_000
            else:
                tarifa = 80_000

        if self.servicio == "Ingreso a parque":
            tarifa += 2500
        elif self.servicio == "Curso de formación":
            tarifa += 7500
        elif self.servicio == "Paquete de viaje":
            tarifa += 10000
        elif self.servicio == "Medicina preventiva":
            tarifa += self.ingresos * 0.10

        return tarifa

pila = []
cola = deque()
lista = []

def formatear_tarifa(valor):
    return f"${valor:,.0f}"

def obtener_datos_estructura():
    if estructura_seleccionada.get() == "Pila":
        return pila
    elif estructura_seleccionada.get() == "Cola":
        return cola
    else:
        return lista

def obtener_fecha():
    d = day_var.get().strip()
    m = month_var.get().strip()
    y = year_var.get().strip()

    if not (d and m and y):
        return ""

    if not (d.isdigit() and m.isdigit() and y.isdigit()):
        return ""

    return f"{int(d):02d}/{int(m):02d}/{y}"

def calcular_tarifa_preview(*args):
    try:
        ingresos_str = entry_ingresos.get().strip()
        servicio = combo_servicio.get().strip()
        modalidad = modalidad_var.get().strip()

        if not ingresos_str or not ingresos_str.isdigit() or not servicio:
            entry_tarifa.config(state="normal")
            entry_tarifa.delete(0, tk.END)
            entry_tarifa.config(state="readonly")
            return

        ingresos = int(ingresos_str)
        temp = EstructuraDatosAfiliado("", 0, "", ingresos, servicio, modalidad, "")
        tarifa = temp.tarifa

        entry_tarifa.config(state="normal")
        entry_tarifa.delete(0, tk.END)
        entry_tarifa.insert(0, formatear_tarifa(tarifa))
        entry_tarifa.config(state="readonly")
    except:
        entry_tarifa.config(state="normal")
        entry_tarifa.delete(0, tk.END)
        entry_tarifa.config(state="readonly")

def actualizar_treeview():
    for item in tree.get_children():
        tree.delete(item)

    for afiliado in obtener_datos_estructura():
        tree.insert(
            "",
            "end",
            values=(
                afiliado.tipo_id,
                afiliado.numero_id,
                afiliado.nombre,
                afiliado.ingresos,
                afiliado.servicio,
                afiliado.modalidad,
                formatear_tarifa(afiliado.tarifa),
                afiliado.fecha_afiliacion
            )
        )

def actualizar_reporte():
    datos = obtener_datos_estructura()

    if estructura_seleccionada.get() == "Pila":
        if datos:
            total = sum(a.tarifa for a in datos)
            texto = f"Suma tarifas: {formatear_tarifa(total)}"
        else:
            texto = "No hay registros"

    elif estructura_seleccionada.get() == "Cola":
        if datos:
            texto = f"Cantidad: {len(datos)}"
        else:
            texto = "No hay registros"

    else:
        if datos:
            promedio = sum(a.ingresos for a in datos) / len(datos)
            texto = f"Promedio ingresos: ${promedio:,.0f}"
        else:
            texto = "No hay registros"

    entry_reporte.config(state="normal")
    entry_reporte.delete(0, tk.END)
    entry_reporte.insert(0, texto)
    entry_reporte.config(state="readonly")

def cambiar_estructura(event=None):
    actualizar_treeview()
    actualizar_reporte()

def limpiar_campos():
    combo_tipo_id.set("")
    entry_numero_id.delete(0, tk.END)
    entry_nombre.delete(0, tk.END)
    entry_ingresos.delete(0, tk.END)
    combo_servicio.set("")
    modalidad_var.set("Empleado")
    day_var.set("")
    month_var.set("")
    year_var.set("")

    entry_tarifa.config(state="normal")
    entry_tarifa.delete(0, tk.END)
    entry_tarifa.config(state="readonly")

    entry_reporte.config(state="normal")
    entry_reporte.delete(0, tk.END)
    entry_reporte.config(state="readonly")

def registrar():
    tipo_id = combo_tipo_id.get().strip()
    numero_id_str = entry_numero_id.get().strip()
    nombre = entry_nombre.get().strip()
    ingresos_str = entry_ingresos.get().strip()
    servicio = combo_servicio.get().strip()
    modalidad = modalidad_var.get().strip()
    fecha_afiliacion = obtener_fecha()

    if not all([tipo_id, numero_id_str, nombre, ingresos_str, servicio, modalidad, fecha_afiliacion]):
        messagebox.showerror("Error", "Todos los campos son requeridos")
        return

    if not numero_id_str.isdigit():
        messagebox.showerror("Error", "Número de identificación debe ser numérico")
        return

    if not ingresos_str.isdigit():
        messagebox.showerror("Error", "Ingresos deben ser numéricos")
        return

    if not re.match(r"^[a-zA-Z\sáéíóúÁÉÍÓÚñÑ]+$", nombre):
        messagebox.showerror("Error", "Nombre debe contener solo letras")
        return

    if not re.match(r"^\d{2}/\d{2}/\d{4}$", fecha_afiliacion):
        messagebox.showerror("Error", "Fecha debe estar en formato dd/mm/aaaa")
        return

    numero_id = int(numero_id_str)
    ingresos = int(ingresos_str)

    afiliado = EstructuraDatosAfiliado(
        tipo_id,
        numero_id,
        nombre,
        ingresos,
        servicio,
        modalidad,
        fecha_afiliacion
    )

    if estructura_seleccionada.get() == "Pila":
        pila.append(afiliado)
    elif estructura_seleccionada.get() == "Cola":
        cola.append(afiliado)
    else:
        lista.append(afiliado)

    actualizar_treeview()
    actualizar_reporte()
    limpiar_campos()

def reporte():
    datos = obtener_datos_estructura()

    if estructura_seleccionada.get() == "Pila":
        total = sum(a.tarifa for a in datos)
        messagebox.showinfo("Reporte Pila", f"Suma de tarifas: {total}")
    elif estructura_seleccionada.get() == "Cola":
        messagebox.showinfo("Reporte Cola", f"Cantidad de registros: {len(datos)}")
    else:
        if datos:
            promedio = sum(a.ingresos for a in datos) / len(datos)
            messagebox.showinfo("Reporte Lista", f"Promedio de ingresos: {promedio}")
        else:
            messagebox.showinfo("Reporte Lista", "No hay registros")

def eliminar():
    if estructura_seleccionada.get() == "Lista":
        numero_id_str = entry_numero_id.get().strip()

        if not numero_id_str.isdigit():
            messagebox.showerror("Error", "Digite número de identificación válido")
            return

        numero_id = int(numero_id_str)
        encontrado = None

        for afiliado in lista:
            if afiliado.numero_id == numero_id:
                encontrado = afiliado
                break

        if not encontrado:
            messagebox.showerror("Error", "Afiliado no encontrado")
            return

        if messagebox.askyesno("Confirmar", f"¿Eliminar {encontrado.nombre}?"):
            lista.remove(encontrado)
            actualizar_treeview()
            actualizar_reporte()
            messagebox.showinfo("Éxito", "Afiliado eliminado")

    else:
        if messagebox.askyesno("Confirmar", f"¿Desapilar/Desencolar de {estructura_seleccionada.get()}?"):
            if estructura_seleccionada.get() == "Pila" and pila:
                pila.pop()
            elif estructura_seleccionada.get() == "Cola" and cola:
                cola.popleft()

            actualizar_treeview()
            actualizar_reporte()
            messagebox.showinfo("Éxito", "Operación realizada")

def abrir_formulario():
    global combo_tipo_id, entry_numero_id, entry_nombre, entry_ingresos, combo_servicio
    global modalidad_var, entry_tarifa, entry_reporte, combo_estructura, tree
    global day_var, month_var, year_var, form

    login_win.destroy()

    form = tk.Tk()
    form.title("Caja Compensándote – Control de Afiliados")
    form.geometry("950x620")
    form.resizable(False, False)

    global estructura_seleccionada
    estructura_seleccionada = tk.StringVar(value="Pila")

    tk.Label(form, text="REGISTRO DE AFILIADOS", font=("Arial", 10, "bold")).place(x=120, y=18)

    tk.Label(form, text="* Tipo de estructura:").place(x=20, y=55)
    combo_estructura = ttk.Combobox(form, textvariable=estructura_seleccionada, values=["Pila", "Cola", "Lista"], state="readonly", width=20)
    combo_estructura.place(x=160, y=55)
    combo_estructura.bind("<<ComboboxSelected>>", cambiar_estructura)

    tk.Label(form, text="* Tipo de identificación:").place(x=20, y=90)
    combo_tipo_id = ttk.Combobox(form, values=["CC", "CE", "NUIP", "PAS"], state="readonly", width=20)
    combo_tipo_id.place(x=160, y=90)

    tk.Label(form, text="* Nro. de identificación:").place(x=20, y=125)
    entry_numero_id = tk.Entry(form, width=24)
    entry_numero_id.place(x=160, y=125)
    vcmd_num = form.register(lambda P: P.isdigit() or P == "")
    entry_numero_id.config(validate="key", validatecommand=(vcmd_num, '%P'))
    tk.Label(form, text="* Nombre completo:").place(x=20, y=160)
    entry_nombre = tk.Entry(form, width=24)
    entry_nombre.place(x=160, y=160)
    vcmd_let = form.register(lambda P: all(c.isalpha() or c.isspace() or c in 'áéíóúÁÉÍÓÚñÑ' for c in P) or P == "")
    entry_nombre.config(validate="key", validatecommand=(vcmd_let, '%P'))
    tk.Label(form, text="* Ingresos actuales:").place(x=20, y=195)
    entry_ingresos = tk.Entry(form, width=24)
    entry_ingresos.place(x=160, y=195)
    vcmd_ing = form.register(lambda P: P.isdigit() or P == "")
    entry_ingresos.config(validate="key", validatecommand=(vcmd_ing, '%P'))
    tk.Label(form, text="* Servicio deseado:").place(x=20, y=230)
    combo_servicio = ttk.Combobox(
        form,
        values=[
            "Subsidio de desempleo",
            "Ingreso a parque",
            "Curso de formación",
            "Paquete de viaje",
            "Medicina preventiva"
        ],
        state="readonly",
        width=20
    )
    combo_servicio.place(x=160, y=230)

    tk.Label(form, text="* Modalidad de empleo:").place(x=20, y=265)
    modalidad_var = tk.StringVar(value="Empleado")
    tk.Radiobutton(form, text="Empleado", variable=modalidad_var, value="Empleado").place(x=160, y=263)
    tk.Radiobutton(form, text="Independiente", variable=modalidad_var, value="Independiente").place(x=250, y=263)

    tk.Label(form, text="Tarifa de afiliación ($):").place(x=20, y=300)
    entry_tarifa = tk.Entry(form, state="readonly", width=24)
    entry_tarifa.place(x=160, y=300)

    tk.Label(form, text="* Fecha de afiliación:").place(x=20, y=335)
    fecha_frame = tk.Frame(form)
    fecha_frame.place(x=160, y=333)

    day_var = tk.StringVar()
    month_var = tk.StringVar()
    year_var = tk.StringVar()

    tk.Spinbox(fecha_frame, from_=1, to=31, width=4, textvariable=day_var).pack(side=tk.LEFT)
    tk.Label(fecha_frame, text="/").pack(side=tk.LEFT)
    tk.Spinbox(fecha_frame, from_=1, to=12, width=4, textvariable=month_var).pack(side=tk.LEFT)
    tk.Label(fecha_frame, text="/").pack(side=tk.LEFT)
    tk.Spinbox(fecha_frame, from_=2020, to=2030, width=6, textvariable=year_var).pack(side=tk.LEFT)

    tk.Button(form, text="Registrar", width=12, command=registrar).place(x=80, y=380)
    tk.Button(form, text="Limpiar", width=12, command=limpiar_campos).place(x=190, y=380)


    tk.Label(form, text="DATOS DE AFILIADOS", font=("Arial", 10, "bold")).place(x=120, y=425)
    combo_ver = ttk.Combobox(form, textvariable=estructura_seleccionada, values=["Pila", "Cola", "Lista"], state="readonly", width=20)
    combo_ver.place(x=160, y=455)
    combo_ver.bind("<<ComboboxSelected>>", cambiar_estructura)

    tk.Button(form, text="Reporte", width=12, command=reporte).place(x=600, y=450)
    tk.Button(form, text="Eliminar", width=12, command=eliminar).place(x=710, y=450)

    tk.Button(form, text="Salir", width=12, command=form.destroy).place(x=825, y=450)

    columns = ("Tipo ID", "Número ID", "Nombre", "Ingresos", "Servicio", "Modalidad", "Tarifa", "Fecha")
    tree = ttk.Treeview(form, columns=columns, show="headings", height=7)

    for col in columns:
        tree.heading(col, text=col)

    tree.column("Tipo ID", width=80, anchor="center")
    tree.column("Número ID", width=95, anchor="center")
    tree.column("Nombre", width=150, anchor="w")
    tree.column("Ingresos", width=90, anchor="center")
    tree.column("Servicio", width=140, anchor="w")
    tree.column("Modalidad", width=110, anchor="center")
    tree.column("Tarifa", width=100, anchor="center")
    tree.column("Fecha", width=100, anchor="center")

    tree.place(x=20, y=490, width=900, height=110)

    entry_ingresos.bind("<KeyRelease>", calcular_tarifa_preview)
    combo_servicio.bind("<<ComboboxSelected>>", calcular_tarifa_preview)
    modalidad_var.trace_add("write", calcular_tarifa_preview)

    cambiar_estructura()
    actualizar_treeview()
    actualizar_reporte()
    form.mainloop()

def login():
    if entry_pass.get() == "Caja":
        abrir_formulario()
    else:
        messagebox.showerror("Error", "Contraseña incorrecta. Debe ser: Caja")

def acerca_de():
    messagebox.showinfo(
        "Acerca de",
        "Caja compensándote\nDesarrollo de aplicación-python tkinter\n\n"
        "Grupo: 301305_115"
    )

login_win = tk.Tk()
login_win.title("Login - Compensándote")
login_win.geometry("320x180")
login_win.resizable(False, False)

tk.Label(login_win, text="Formulario de inicio de sesion", font=("Arial", 14, "bold")).pack(pady=10)
tk.Label(login_win, text="* Contraseña:").pack()

entry_pass = tk.Entry(login_win, show="*")
entry_pass.pack(pady=5)

button_frame = tk.Frame(login_win)
button_frame.pack(pady=10)

tk.Button(button_frame, text="Ingresar", command=login).pack(side=tk.LEFT, padx=5)
tk.Button(button_frame, text="Salir", command=login_win.destroy).pack(side=tk.LEFT, padx=5)

menubar = tk.Menu(login_win)
menubar.add_command(label="Acerca de", command=acerca_de)
login_win.config(menu=menubar)

login_win.mainloop()