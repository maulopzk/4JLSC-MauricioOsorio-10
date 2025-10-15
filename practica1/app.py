from formulario import Formulario

def centrar_ventana():
    ancho = 900
    alto = 520
    ventana = Formulario(ancho,alto,titulo_ventana="Actividad 10")
    ventana.update_idletasks()  
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()
    x = (pantalla_ancho // 2) - (ancho // 2)
    y = (pantalla_alto // 2) - (alto // 2)
    ventana.geometry(f"{ancho}x{alto}+{x}+{y}")
    return ventana


if __name__ == "__main__":
    centrar_ventana().mainloop()

