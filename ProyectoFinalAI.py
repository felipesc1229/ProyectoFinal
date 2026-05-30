from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
import os

# ── Paleta de colores ─────────────────────────────────────────────────────────
BG          = "#F4F6F9"   # fondo general
PANEL       = "#FFFFFF"   # tarjetas / paneles
ACCENT      = "#4A90D9"   # azul principal
ACCENT_HOV  = "#357ABD"   # hover del botón primario
BTN_DEL     = "#E05C5C"   # rojo eliminar
BTN_DEL_HOV = "#C0392B"
BTN_UPD     = "#5BAD72"   # verde actualizar
BTN_UPD_HOV = "#3D8B57"
BTN_CLR     = "#A0A8B0"   # gris limpiar
BTN_CLR_HOV = "#7F8A96"
TEXT        = "#2C3E50"   # texto principal
SUBTEXT     = "#7F8C8D"   # texto secundario
ROW_ALT     = "#EAF2FB"   # filas alternas de la tabla
HDR_BG      = "#4A90D9"   # cabecera tabla
HDR_FG      = "#FFFFFF"

FONT_TITLE  = ("Segoe UI", 16, "bold")
FONT_LABEL  = ("Segoe UI", 10)
FONT_ENTRY  = ("Segoe UI", 10)
FONT_BTN    = ("Segoe UI", 10, "bold")
FONT_TABLE  = ("Segoe UI", 10)


def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


# ── Base de datos ─────────────────────────────────────────────────────────────
conn   = sqlite3.connect("personas.db")
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS personas (
        id     INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        edad   INTEGER NOT NULL
    )
''')
conn.commit()


def insertar(nombre, edad):
    cursor.execute("INSERT INTO personas (nombre, edad) VALUES (?, ?)", (nombre, edad))
    conn.commit()

def leer():
    cursor.execute("SELECT * FROM personas")
    return cursor.fetchall()

def actualizar(id, nombre, edad):
    cursor.execute("UPDATE personas SET nombre=?, edad=? WHERE id=?", (nombre, edad, id))
    conn.commit()

def eliminar(id):
    cursor.execute("DELETE FROM personas WHERE id=?", (id,))
    conn.commit()


# ── Terminal ──────────────────────────────────────────────────────────────────
def menu_terminal():
    limpiar_pantalla()
    while True:
        print("\n=== Cantidad Personas - Terminal ===")
        print("1. Agregar persona")
        print("2. Ver personas")
        print("3. Actualizar persona")
        print("4. Eliminar persona")
        print("5. Salir")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            edad   = input("Edad: ")
            insertar(nombre, int(edad))
            print("Persona agregada.")
        elif opcion == "2":
            filas = leer()
            if filas:
                print("=" * 35)
                print(f"\n{'ID':<5} {'Nombre':<20} {'Edad'}")
                print("=" * 35)
                for f in filas:
                    print(f"{f[0]:<5} {f[1]:<20} {f[2]}")
                print("=" * 35)
            else:
                print("No hay personas registradas.")
        elif opcion == "3":
            id     = int(input("ID a actualizar: "))
            nombre = input("Nuevo nombre: ")
            edad   = int(input("Nueva edad: "))
            actualizar(id, nombre, edad)
            print("Persona actualizada.")
        elif opcion == "4":
            id = int(input("ID a eliminar: "))
            eliminar(id)
            print("Persona eliminada.")
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opcion invalida.")


# ── Helpers de estilo ─────────────────────────────────────────────────────────
def boton(parent, texto, color, hover_color, comando, ancho=14):
    """Botón plano con efecto hover."""
    b = Button(
        parent, text=texto, command=comando,
        bg=color, fg=PANEL, activebackground=hover_color, activeforeground=PANEL,
        font=FONT_BTN, relief=FLAT, cursor="hand2",
        width=ancho, padx=8, pady=6, bd=0
    )
    b.bind("<Enter>", lambda e: b.config(bg=hover_color))
    b.bind("<Leave>", lambda e: b.config(bg=color))
    return b

def separador(parent, fila, cols):
    Frame(parent, bg="#E0E6ED", height=1).grid(
        row=fila, column=0, columnspan=cols, sticky="ew", pady=(0, 10)
    )


# ── GUI principal ─────────────────────────────────────────────────────────────
def iniciar_gui():
    ventana = Tk()
    ventana.title("Gestor de Personas")
    ventana.geometry("620x520")
    ventana.resizable(False, False)
    ventana.configure(bg=BG)

    # ── Título ────────────────────────────────────────────────────────────────
    header = Frame(ventana, bg=ACCENT, pady=14)
    header.pack(fill=X)

    Label(header, text="Gestor de Personas", font=FONT_TITLE,
          bg=ACCENT, fg=PANEL).pack()
    Label(header, text="Administra tu base de datos de forma sencilla",
          font=("Segoe UI", 9), bg=ACCENT, fg="#D6E8F8").pack()

    # ── Contenido ─────────────────────────────────────────────────────────────
    contenido = Frame(ventana, bg=BG, padx=20, pady=14)
    contenido.pack(fill=BOTH, expand=True)

    # Tarjeta del formulario
    card = Frame(contenido, bg=PANEL, padx=18, pady=14,
                 highlightbackground="#D5DCE6", highlightthickness=1)
    card.pack(fill=X, pady=(0, 12))

    Label(card, text="DATOS DE LA PERSONA", font=("Segoe UI", 8, "bold"),
          bg=PANEL, fg=SUBTEXT).grid(row=0, column=0, columnspan=4,
                                      sticky=W, pady=(0, 8))

    # Campos
    Label(card, text="Nombre", font=FONT_LABEL, bg=PANEL, fg=TEXT).grid(
        row=1, column=0, sticky=W, padx=(0, 10))
    entry_nombre = Entry(card, width=24, font=FONT_ENTRY,
                         relief=FLAT, bd=0, bg="#EEF2F7", fg=TEXT,
                         insertbackground=ACCENT)
    entry_nombre.grid(row=1, column=1, ipady=6, padx=(0, 20))

    Label(card, text="Edad", font=FONT_LABEL, bg=PANEL, fg=TEXT).grid(
        row=1, column=2, sticky=W, padx=(0, 10))
    entry_edad = Entry(card, width=8, font=FONT_ENTRY,
                       relief=FLAT, bd=0, bg="#EEF2F7", fg=TEXT,
                       insertbackground=ACCENT)
    entry_edad.grid(row=1, column=3, ipady=6)

    separador(card, 2, 4)

    # Botones de acción
    fila_btn = Frame(card, bg=PANEL)
    fila_btn.grid(row=3, column=0, columnspan=4, pady=(0, 4))

    def insertar_gui():
        nombre = entry_nombre.get().strip()
        edad   = entry_edad.get().strip()
        if not nombre or not edad:
            messagebox.showwarning("Campos incompletos", "Completa nombre y edad antes de continuar.")
            return
        try:
            insertar(nombre, int(edad))
        except ValueError:
            messagebox.showerror("Error", "La edad debe ser un numero entero.")
            return
        limpiar_campos()
        cargar()
        status_var.set("Persona agregada correctamente.")

    def actualizar_gui():
        seleccion = tabla.focus()
        if not seleccion:
            messagebox.showwarning("Sin seleccion", "Selecciona una fila de la tabla.")
            return
        nombre = entry_nombre.get().strip()
        edad   = entry_edad.get().strip()
        if not nombre or not edad:
            messagebox.showwarning("Campos incompletos", "Completa nombre y edad antes de actualizar.")
            return
        try:
            id = tabla.item(seleccion)["values"][0]
            actualizar(id, nombre, int(edad))
        except ValueError:
            messagebox.showerror("Error", "La edad debe ser un numero entero.")
            return
        limpiar_campos()
        cargar()
        status_var.set("Registro actualizado.")

    def eliminar_gui():
        seleccion = tabla.focus()
        if not seleccion:
            messagebox.showwarning("Sin seleccion", "Selecciona una fila de la tabla.")
            return
        nombre_sel = tabla.item(seleccion)["values"][1]
        if messagebox.askyesno("Confirmar", f"Eliminar a \"{nombre_sel}\"?"):
            id = tabla.item(seleccion)["values"][0]
            eliminar(id)
            limpiar_campos()
            cargar()
            status_var.set(f"\"{nombre_sel}\" eliminado.")

    def limpiar_campos():
        entry_nombre.delete(0, END)
        entry_edad.delete(0, END)
        if tabla.selection():
            tabla.selection_remove(tabla.selection())

    def seleccionar_fila(event):
        seleccion = tabla.focus()
        if not seleccion:
            return
        valores = tabla.item(seleccion)["values"]
        entry_nombre.delete(0, END)
        entry_nombre.insert(0, valores[1])
        entry_edad.delete(0, END)
        entry_edad.insert(0, valores[2])
        status_var.set(f"Editando: {valores[1]}")

    def cargar():
        for fila in tabla.get_children():
            tabla.delete(fila)
        for i, fila in enumerate(leer()):
            tag = "par" if i % 2 == 0 else "impar"
            tabla.insert("", "end", values=fila, tags=(tag,))

    boton(fila_btn, "Agregar",    ACCENT,   ACCENT_HOV,  insertar_gui).pack(side=LEFT, padx=4)
    boton(fila_btn, "Actualizar", BTN_UPD,  BTN_UPD_HOV, actualizar_gui).pack(side=LEFT, padx=4)
    boton(fila_btn, "Eliminar",   BTN_DEL,  BTN_DEL_HOV, eliminar_gui).pack(side=LEFT, padx=4)
    boton(fila_btn, "Limpiar",    BTN_CLR,  BTN_CLR_HOV, limpiar_campos, ancho=10).pack(side=LEFT, padx=4)

    # ── Tabla ─────────────────────────────────────────────────────────────────
    tabla_frame = Frame(contenido, bg=PANEL,
                        highlightbackground="#D5DCE6", highlightthickness=1)
    tabla_frame.pack(fill=BOTH, expand=True)

    style = ttk.Style()
    style.theme_use("clam")

    style.configure("Custom.Treeview",
                    background=PANEL,
                    foreground=TEXT,
                    fieldbackground=PANEL,
                    rowheight=28,
                    font=FONT_TABLE,
                    borderwidth=0)
    style.configure("Custom.Treeview.Heading",
                    background=HDR_BG,
                    foreground=HDR_FG,
                    font=("Segoe UI", 10, "bold"),
                    relief=FLAT)
    style.map("Custom.Treeview",
              background=[("selected", ACCENT)],
              foreground=[("selected", PANEL)])
    style.map("Custom.Treeview.Heading",
              background=[("active", ACCENT_HOV)])

    scrollbar = ttk.Scrollbar(tabla_frame, orient=VERTICAL)
    tabla = ttk.Treeview(tabla_frame,
                         columns=("ID", "Nombre", "Edad"),
                         show="headings",
                         style="Custom.Treeview",
                         yscrollcommand=scrollbar.set)
    scrollbar.config(command=tabla.yview)

    tabla.heading("ID",     text="ID")
    tabla.heading("Nombre", text="Nombre")
    tabla.heading("Edad",   text="Edad")
    tabla.column("ID",     width=50,  anchor=CENTER)
    tabla.column("Nombre", width=340, anchor=W)
    tabla.column("Edad",   width=80,  anchor=CENTER)

    tabla.tag_configure("par",   background=PANEL)
    tabla.tag_configure("impar", background=ROW_ALT)

    tabla.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    tabla.bind("<<TreeviewSelect>>", seleccionar_fila)

    # ── Barra de estado ───────────────────────────────────────────────────────
    status_var = StringVar(value="Listo.")
    Label(ventana, textvariable=status_var, font=("Segoe UI", 8),
          bg="#DDE3EC", fg=SUBTEXT, anchor=W, padx=12, pady=4).pack(fill=X, side=BOTTOM)

    cargar()
    ventana.mainloop()


# ── Entrada ───────────────────────────────────────────────────────────────────
limpiar_pantalla()
print("Como quieres usar el programa?")
print("1. Ventana Aparte (Tkinter)")
print("2. Terminal (cmd)")
modo = input("Elige: ")
if modo == "1":
    iniciar_gui()
elif modo == "2":
    menu_terminal()
else:
    print("Opcion invalida.")
conn.close()