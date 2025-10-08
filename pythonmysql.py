#importar modulos requeridos
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from clientes import *
from conexion import *

class formularioClientes:
     
 global base
 base =None  

 global TextBoxId
 textboxId =None

 global textboxNombres
 textboxNombres = None

 global textboxApellidos
 textboxApellidos =None

 global combo
 combo =None

 global groupBox
 groupbox =None

 global tree
 tree =None

def formulario():

    global TextBoxId
    global textboxNombres
    global textboxApellidos
    global combo
    global base
    global groupBox
    global tree

    try:
            base = Tk()
            base.geometry("1200x300")
            base.title("Formulario Clientes")
            
            groupBox = LabelFrame(base,text="Datos del personal",padx=5,pady=5)#panel principal
            groupBox.grid(row=0,column=0,padx=10,pady=10)

            LabelId = Label(groupBox,text="ID: ",width=13,font=("Arial",12)).grid(row=0,column=0,padx=10,pady=10)
            textBoxId = Entry(groupBox,width=20,font=("Arial",12))
            textBoxId.grid(row=0,column=1,padx=10,pady=10)
            
            LabelNombres = Label(groupBox, text="Nombres: ", width=13, font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=10)
            textboxNombres = Entry(groupBox, width=20, font=("Arial", 12))
            textboxNombres.grid(row=1, column=1, padx=10, pady=10)

            LabelApellidos = Label(groupBox, text="Apellidos: ", width=13, font=("Arial", 12)).grid(row=2, column=0, padx=10, pady=10)
            textboxApellidos = Entry(groupBox, width=20, font=("Arial", 12))
            textboxApellidos.grid(row=2, column=1, padx=10, pady=10)

            Labelsexo = Label(groupBox, text="sexo: ", width=13, font=("Arial", 12)).grid(row=3, column=0, padx=10, pady=10)
            selecionSexo = StringVar()
            combo=ttk.Combobox(groupBox,values=["Masculino","Femenino"],textvariable=selecionSexo)
            combo.grid(row=3,column=1,padx=10,pady=10)
            selecionSexo.set("Masculino")

            Button(groupBox,text="Guardar",width=10,font=("Arial",12),command=guardarRegistros).grid(row=4,column=0,padx=10,pady=10)
            Button(groupBox, text="Modificar", width=10, font=("Arial", 12)).grid(row=4, column=1, padx=10, pady=10)
            Button(groupBox, text="Eliminar", width=10, font=("Arial", 12)).grid(row=4, column=2, padx=10, pady=10)

            groupBox = LabelFrame(base, text="Lista de personal", padx=5, pady=5)  # panel
            groupBox.grid(row=0, column=1, padx=10, pady=10)

            #crear un treeview

            #configurar columnas

            tree = ttk.Treeview(groupBox, column=("ID", "Nombres", "Apellidos","Sexo"), show='headings', height=10)

            tree.column("#1", anchor=CENTER)
            tree.heading("#1", text="ID")
            tree.column("#2", anchor=CENTER)
            tree.heading("#2", text="Nombres")
            tree.column("#3", anchor=CENTER)
            tree.heading("#3", text="Apellidos")
            tree.column("#4", anchor=CENTER)
            tree.heading("#4", text="Sexo")

            tree.pack()#como el main lop
            base.mainloop()#siempre va al final
    except ValueError as error:
            print("error al mostrar la interfaz: {}".format (error))

def guardarRegistros():

        global textboxNombres, textboxApellidos,combo,groupBox

        try:
            #verificar si los widgets estan inicializados
            if textboxNombres is None or textboxApellidos is None or combo is None:
                print("los widgets no estan inicializados")
                return
            
            nombres = textboxNombres.get()
            apellidos = textboxApellidos.get()
            sexo = combo.get()

            cclientes.ingresarClientes(nombres,apellidos,sexo)
            messagebox.showinfo("informacion","los datos se guardaron")

            #limpiar los campos despues de ingresar 
            textboxNombres.delete(0,END)
            textboxApellidos.delete(0,END)
        except ValueError as error:
             print("error al guardar los datos".format(error))

formulario()  