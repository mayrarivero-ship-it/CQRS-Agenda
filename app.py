import tkinter as tk
from tkinter import messagebox
from commands import crear_evento, eliminar_evento, editar_evento
from queries import obtener_eventos
from database import init_db

# inicializar BD
init_db()

def guardar():
    titulo = entry_titulo.get()
    descripcion = entry_descripcion.get()
    fecha = entry_fecha.get()
    hora = entry_hora.get()
    lugar = entry_lugar.get()

    if titulo == "" or fecha == "" or hora == "":
        messagebox.showerror("Error", "Campos obligatorios vacíos")
        return

    crear_evento(titulo, descripcion, fecha, hora, lugar)
    messagebox.showinfo("Éxito", "Evento guardado")
    limpiar()
    listar()

def listar():
    lista.delete(0, tk.END)
    eventos = obtener_eventos()

    for e in eventos:
        lista.insert(tk.END, f"{e[0]} - {e[1]} | {e[3]} {e[4]} | {e[5]}")

def eliminar():
    seleccion = lista.curselection()
    if not seleccion:
        messagebox.showerror("Error", "Seleccione un evento")
        return

    texto = lista.get(seleccion)
    evento_id = int(texto.split(" - ")[0])

    eliminar_evento(evento_id)
    listar()

def editar():
    seleccion = lista.curselection()
    if not seleccion:
        messagebox.showerror("Error", "Seleccione un evento")
        return

    texto = lista.get(seleccion)
    evento_id = int(texto.split(" - ")[0])

    editar_evento(
        evento_id,
        entry_titulo.get(),
        entry_descripcion.get(),
        entry_fecha.get(),
        entry_hora.get(),
        entry_lugar.get()
    )

    listar()

def limpiar():
    entry_titulo.delete(0, tk.END)
    entry_descripcion.delete(0, tk.END)
    entry_fecha.delete(0, tk.END)
    entry_hora.delete(0, tk.END)
    entry_lugar.delete(0, tk.END)

# UI
ventana = tk.Tk()
ventana.title("Agenda CQRS 📅")

tk.Label(ventana, text="Título").pack()
entry_titulo = tk.Entry(ventana)
entry_titulo.pack()

tk.Label(ventana, text="Descripción").pack()
entry_descripcion = tk.Entry(ventana)
entry_descripcion.pack()

tk.Label(ventana, text="Fecha").pack()
entry_fecha = tk.Entry(ventana)
entry_fecha.pack()

tk.Label(ventana, text="Hora").pack()
entry_hora = tk.Entry(ventana)
entry_hora.pack()

tk.Label(ventana, text="Lugar").pack()
entry_lugar = tk.Entry(ventana)
entry_lugar.pack()

tk.Button(ventana, text="Guardar", command=guardar).pack()
tk.Button(ventana, text="Listar", command=listar).pack()
tk.Button(ventana, text="Eliminar", command=eliminar).pack()
tk.Button(ventana, text="Editar", command=editar).pack()

lista = tk.Listbox(ventana, width=60)
lista.pack()

ventana.mainloop()