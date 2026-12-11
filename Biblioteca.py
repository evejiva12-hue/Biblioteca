# Lista de los libros disponibles
clientes = [# lista
    { #diccionario
        "documento" : 1020, #"clave": valor
        "nombre" : "Maria lopez",
        "descuento" : 10 # 10% por ser nuevo cliente 
    }
]

#funciones def
def registrarIngreso(listaClientes):
    print("Registro Nuevo Cliente ")
    documento = input("Ingrese el documento: ").strip()#strip elimina espacios en blanco
    nombre = input("Ingrese el nombre del cliente: ").strip()
    
    if documento =="" or nombre == "":
        print("Error: debes llenar los campos documento y nombre ")
        return
    
    #revisar si esta o no registrado
    for clientes in listaClientes:
        if clientes["documento"] == documento:
            print("Ese cliente ya existe ({clientes['nombre']}) y tiene {clientes['descuento']}% de descuento")
            return
    
    nuevoCliente = {
        "documento" : 1030, 
        "nombre" : "Ana Garcia",
        "descuento" : 10 
    }
    listaClientes.append(nuevoCliente)# mete el diccionario nuevo a la lista 
    print("Bienvenida {nombre}! se guardo un 10% de descuento")
    

        

            
            
                
