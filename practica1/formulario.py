import tkinter as tk
from tkinter import ttk,messagebox #agregar datos en forma de tabla y una ventana emergente
from registroBd import RegistroBD


class Formulario(tk.Tk):
    #constructor de la clase formulario
    
    def __init__(self,ancho = 900, alto = 520,titulo_ventana = ""):
        super().__init__()
        
        #se definen las dimensiones de la ventana principal
        self.title(titulo_ventana)
        self.geometry(f"{ancho}x{alto}")
        self.resizable(True,True)


        #informacion base de datos
        self.HOST = "localhost"
        self.PORT = 3306
        self.USER = "root"
        self.PASSWORD = "3844"
        self.DATABASE = "paciente"

        #por medio de repo se le pasan los parametros al constructor de la clase registroBD
        self.base_datos = RegistroBD(self.HOST, self.PORT, self.USER,self.PASSWORD, self.DATABASE) 
        self.crearControles()
        self.configurarTree()

    def crearControles(self):

        frmTop = ttk.Frame(self)
        frmTop.pack(side = tk.TOP ,fill = "x", padx = 10, pady = 10)
        ttk.Label(frmTop,text = "Busqueda (nombre,apellidos o telefono):").pack(side=tk.LEFT)
        #creacion de las entradas
        self.entradaBusqueda = ttk.Entry(frmTop,width=40)
        self.entradaBusqueda.pack(side = tk.LEFT, padx=5)
        #creacion de los botones

        #buscar
        self.botonBuscar = ttk.Button(frmTop, text = "Buscar", command=self.botonBuscar)
        self.botonBuscar.pack()

        #self.botonBuscar.pack(side=tk.LEFT,padx=5)
        #ver todos
        self.botonVerAll = ttk.Button(frmTop, text = "Ver todos", command=self.cargarRegistro)
        self.botonVerAll.pack()
        #self.botonVerAll.pack(side=tk.LEFT)
        
        #frame es una caja contenedora
        frmGrid = ttk.Frame(self)
        frmGrid.pack(side = tk.TOP, fill=tk.BOTH,expand=True,padx=10,pady=(0,10))


        #crear un treeview, se inserta la tabla en el frame 
        self.tabla = ttk.Treeview(frmGrid, show = "headings") #sin definir columnas ni id de columnas
        #posicionamiento del tree
        self.tabla.pack(side=tk.LEFT,fill=tk.BOTH,expand=True)

        eje_y = ttk.Scrollbar(frmGrid, orient="vertical",command=self.tabla.xview) #scroll en eje y
        eje_x = ttk.Scrollbar(frmGrid, orient="horizontal",command=self.tabla.xview) #scroll en eje x

        self.tabla.configure(yscrollcommand=eje_y.set,xscrollcommand=eje_x.set) #se agregan ambos ejes al tree
        eje_y.pack(side = tk.RIGHT,fill=tk.Y)
        eje_x.pack(side=tk.BOTTOM,fill= tk.X)

    def configurarTree(self):
        columnas = ["Id","Nombre(s)","Apellidos","Telefono","Estatura","Edad","Genero"]
        self.tabla["columns"] = columnas
        for text_heading in columnas:
            self.tabla.heading(text_heading, text=text_heading) # se agregan los headings
            self.tabla.column(text_heading,width=60)

    
    def limpiarTreeView(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

    def llenarTreeView(self, filas):

        self.limpiarTreeView()
        #print(f"Contenido de la lista: {filas}")

        for fila in filas:
            valores = (
                fila.get("id_paciente",""),
                fila.get("Nombre",""),
                fila.get("Apellidos",""),
                fila.get("Telefono",""),
                fila.get("Estatura",""),
                fila.get("Edad",""),
                fila.get("Genero",""),

            )
            self.tabla.insert("", tk.END, values=valores)

    
    def botonBuscar(self):

        self.limpiarTreeView()
        cadena_entrada = self.entradaBusqueda.get().strip() #recibe el valor de la entrada
        #print(f"Valor a buscar: {cadena_entrada}")
        try:
            if not cadena_entrada: # si la entrada esta vacia
                resultados = self.base_datos.getRegistros()

            else: #si se ingresa una valor en la entrada de busqueda
                resultados = self.base_datos.buscarUsuarios(cadena_entrada)
                
            if len(resultados) == 0:
                messagebox.showinfo("Sin resultado","No se encontraron registros con ese criterio")
            else:
                #print(f"Lista del metodo botonBuscar {resultados}")
                for paciente in resultados:  # resultados es tu lista de diccionarios
                    self.tabla.insert("", "end", values=(
                        paciente["id_paciente"],
                        paciente["Nombre"],
                        paciente["Apellidos"],
                        paciente["Telefono"],
                        float(paciente["Estatura"]),  # Decimal a float
                        paciente["Edad"],
                        paciente["Genero"]
                    ))
            
        except Exception as ex:
            messagebox.showerror("Error",f"Error en la busqueda: {ex}")
    
    def cargarRegistro(self):

        try:
            lista = self.base_datos.getRegistros()
            self.llenarTreeView(lista)
        except Exception as ex:
            messagebox.showerror("Error al cargar registros: {ex}")

        

        

    

        
    